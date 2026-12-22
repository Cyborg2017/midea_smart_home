"""Midea Smart Home Cloud API client."""

import asyncio
import hashlib
import hmac
import ipaddress
import json
import logging
import time
from datetime import UTC, datetime
from pathlib import Path
from secrets import token_hex
from typing import Any, cast
from urllib.parse import urlparse
from uuid import uuid4

from aiohttp import ClientConnectionError, ClientSession, ClientTimeout
from homeassistant.helpers.aiohttp_client import async_get_clientsession

from ..const import PLUGIN_DEVICE_PATH

from .exceptions import (
    TRANSIENT_CLOUD_ERROR_CODES,
    CloudLoginError,
    ElementMissing,
)
from .security import CloudSecurity, MeijuCloudSecurity

SN8_MIN_SERIAL_LENGTH = 17
# Max automatic relogin attempts after a token-invalid response (40002 etc.)
TOKEN_INVALID_RELOGIN_LIMIT = 3
# Minimum seconds between automatic relogins. Every successful login makes the
# Midea app notify the user about a new signed-in device, so relogin storms must
# never be allowed to repeat more often than this.
LOGIN_MIN_INTERVAL = 30
# Don't restore a session with less than this many seconds left.
SESSION_RESTORE_MIN_REMAINING = 60
# Fallback only when the login response omits `mdata.expired` (normally present).
# The real TTL is whatever the server returns; this value is unconfirmed.
TOKEN_FALLBACK_TTL = 24 * 3600

from .logger import prefix_logger

_LOGGER = logging.getLogger(__name__)
_LOGGER = prefix_logger(_LOGGER, "[cloud]")

def with_cache_buster(data: dict[str, Any]) -> dict[str, Any]:
    """Add per-request unique fields so the gateway cannot serve a cached reply.

    The App plugin gateways cache responses keyed by the request payload, so a
    body that only carries an appliance id keeps returning the first response
    for hours.  The washing machine endpoints already send these fields; mirror
    them for every plugin request.
    """
    if "stamp" in data or "reqId" in data:
        return data
    return {
        **data,
        "stamp": datetime.now().strftime("%Y%m%d%H%M%S"),
        "reqId": str(uuid4()),
    }

SUPPORTED_CLOUDS = {
    "Meiju Cloud": {
        "default": True,
        "class_name": "MeijuCloud",
        "app_id": "900",
        "app_key": "46579c15",
        "login_key": "ad0ee21d48a64bf49f4fb583ab76e799",
        "iot_key": bytes.fromhex(
            format(9795516279659324117647275084689641883661667, "x"),
        ).decode(),
        "hmac_key": bytes.fromhex(
            format(117390035944627627450677220413733956185864939010425, "x"),
        ).decode(),
        "api_url": "https://mp-prod.smartmidea.net/mas/v5/app/proxy?alias=",
    },
}

def get_default_cloud() -> str:
    for key, value in SUPPORTED_CLOUDS.items():
        if cast(dict, value).get("default"):
            return key
    raise ElementMissing


class MideaCloud:
    """Midea Cloud base class."""

    def __init__(
        self,
        session: ClientSession,
        security: CloudSecurity,
        app_id: str,
        app_key: str,
        account: str,
        password: str,
        api_url: str,
        session_file: str | Path | None = None,
    ) -> None:
        self._device_id = CloudSecurity.get_deviceid(account)
        self._session = session
        self._security = security
        self._api_lock = asyncio.Lock()
        self._app_id = app_id
        self._app_key = app_key
        self._account = account
        self._password = password
        self._api_url = api_url
        # On-disk session cache; lets a valid token survive HA restarts.
        self._session_file: Path | None = Path(session_file) if session_file else None
        self._access_token: str | None = None
        self._uid: str | None = None
        # Numeric IoT user id, used by H5/plugin endpoints that identify the
        # user by this value instead of the (GUID) account uid.
        self._iot_user_id: str | None = None
        self._login_id = ""
        # Token expiry (epoch ms, 0 = unknown); persisted so the reuse path can log remaining TTL.
        self._token_expires_at: float = 0.0
        # (code, msg) of the last non-zero cloud response, None on success
        self._last_error: tuple[int, str] | None = None
        # Consecutive automatic relogins triggered by token-invalid responses
        self._token_invalid_retry_count = 0
        # Monotonic timestamp of the last login attempt (rate limiting)
        self._last_login_at = 0.0
        # Serializes concurrent 40002 relogins so N simultaneous token-invalid
        # requests trigger at most one password login (each pushes an app alert).
        self._relogin_lock = asyncio.Lock()
        # Appliance project number reported by the device status
        self._project_no_map: dict[int, str] = {}

    async def _load_stored_session(self) -> dict[str, Any] | None:
        """Load a persisted session, or None if missing/unreadable/expired."""
        if self._session_file is None:
            return None
        try:
            raw = await asyncio.to_thread(
                self._session_file.read_text, encoding="utf-8"
            )
        except FileNotFoundError:
            return None
        except OSError as e:
            _LOGGER.debug("persisted session unreadable: %s", e)
            return None
        try:
            session = json.loads(raw)
        except json.JSONDecodeError as e:
            _LOGGER.debug("persisted session unreadable: %s", e)
            return None
        if not isinstance(session, dict) or not session.get("access_token"):
            return None
        try:
            expires_at = float(session.get("expires_at", 0) or 0)
        except (TypeError, ValueError):
            return None
        if expires_at - time.time() < SESSION_RESTORE_MIN_REMAINING:
            return None
        return session

    async def _persist_session(self, session: dict[str, Any]) -> None:
        """Atomically write the current session to disk (best effort)."""
        path = self._session_file
        if path is None:
            return

        def _write() -> None:
            path.parent.mkdir(parents=True, exist_ok=True)
            tmp = path.with_suffix(path.suffix + ".tmp")
            tmp.write_text(json.dumps(session, ensure_ascii=False), encoding="utf-8")
            tmp.replace(path)

        try:
            await asyncio.to_thread(_write)
        except OSError as e:
            _LOGGER.warning("failed to persist cloud session: %s", e)

    async def _invalidate_persisted_session(self) -> None:
        """Drop the persisted session after the server rejected the token."""
        self._token_expires_at = 0.0
        self._access_token = None
        path = self._session_file
        if path is None:
            return

        def _delete() -> None:
            if path.exists():
                path.unlink()

        try:
            await asyncio.to_thread(_delete)
        except OSError as e:
            _LOGGER.debug("failed to delete persisted session: %s", e)

    def _make_general_data(self) -> dict[str, Any]:
        return {}

    @property
    def uid(self) -> str | None:
        """Return the account uid of the logged-in user."""
        return self._uid

    @property
    def iot_user_id(self) -> str | None:
        """Return the numeric IoT user id of the logged-in user."""
        return self._iot_user_id

    @staticmethod
    def _is_login_endpoint(endpoint: str) -> bool:
        """Check whether an endpoint belongs to the login flow (no relogin retry)."""
        return "/user/login" in endpoint or "/unitcenter/router/" in endpoint

    @staticmethod
    def _is_token_invalid_response(response: dict) -> bool:
        """Check whether a cloud response indicates an invalid access token."""
        try:
            code = int(response.get("code", -1))
        except (TypeError, ValueError):
            code = -1
        if code == 40002:
            return True
        msg = str(response.get("msg") or response.get("message") or "")
        msg_lower = msg.lower()
        return (
            "user token not exist" in msg_lower
            or ("token" in msg_lower and "not exist" in msg_lower)
            or "token校验不通过" in msg
        )

    def _relogin_allowed(self) -> bool:
        """Rate-limit automatic relogins so the cloud/app is not spammed."""
        elapsed = time.monotonic() - self._last_login_at
        if elapsed < LOGIN_MIN_INTERVAL:
            _LOGGER.warning(
                "skip auto relogin: last login %.0fs ago (min interval %ss)",
                elapsed,
                LOGIN_MIN_INTERVAL,
            )
            return False
        return True

    async def _api_request(
        self,
        endpoint: str,
        data: dict[str, Any],
        header: dict[str, Any] | None = None,
        method: str = "POST",
        _retried_after_login: bool = False,
    ) -> dict | None:
        header = header or {}
        if method == "GET":
            # GET endpoints (e.g. /v1/appliance/linkType/<id>) carry no body;
            # the sign is computed over an empty payload.
            dump_data = ""
        else:
            if not data.get("reqId"):
                data.update({"reqId": token_hex(16)})
            if not data.get("stamp"):
                data.update(
                    {"stamp": datetime.now(tz=UTC).strftime("%Y%m%d%H%M%S")},
                )
            dump_data = json.dumps(data)
        random = str(int(time.time()))
        url = self._api_url + endpoint
        sign = self._security.sign("", dump_data, random)
        header.update(
            {
                "content-type": "application/json; charset=utf-8",
                "secretVersion": "1",
                "sign": sign,
                "random": random,
            },
        )
        if self._uid is not None:
            header.update({"uid": self._uid})
        if self._access_token is not None:
            header.update({"accessToken": self._access_token})
        response: dict = {"code": -1}
        for attempt in range(3):
            try:
                async with self._api_lock:
                    r = await self._session.request(
                        method,
                        url,
                        headers=header,
                        data=dump_data or None,
                        timeout=ClientTimeout(10),
                    )
                    raw = await r.read()
                    response = json.loads(raw)
                    code = int(response.get("code", -1))
                    if code in TRANSIENT_CLOUD_ERROR_CODES and attempt < 2:
                        _LOGGER.debug(
                            "transient error, retrying: endpoint=%s code=%s",
                            endpoint, code,
                        )
                        await asyncio.sleep(1.0 * (attempt + 1))
                        continue
                    break
            except (TimeoutError, ClientConnectionError, json.JSONDecodeError) as e:
                _LOGGER.warning("request failed: endpoint=%s error=%s", endpoint, repr(e))
        code = int(response.get("code", -1))
        if code == 0 and "data" in response:
            self._last_error = None
            if _retried_after_login or not self._is_login_endpoint(endpoint):
                self._token_invalid_retry_count = 0
            return cast(dict, response["data"])
        if (
            not _retried_after_login
            and not self._is_login_endpoint(endpoint)
            and self._is_token_invalid_response(response)
        ):
            if self._token_invalid_retry_count >= TOKEN_INVALID_RELOGIN_LIMIT:
                _LOGGER.warning(
                    "token invalid relogin retries exhausted: endpoint=%s retry_count=%s",
                    endpoint,
                    self._token_invalid_retry_count,
                )
                return None
            # Token rejected; drop it so login() won't resurrect it.
            await self._invalidate_persisted_session()
            relogged_in = False
            try:
                async with self._relogin_lock:
                    # A concurrent relogin may have refreshed the token already;
                    # if so, skip the password login and just retry the request.
                    if self._access_token is not None:
                        relogged_in = True
                    elif self._relogin_allowed():
                        self._token_invalid_retry_count += 1
                        _LOGGER.warning(
                            "token invalid, relogin and retry: endpoint=%s retry_count=%s",
                            endpoint,
                            self._token_invalid_retry_count,
                        )
                        self._access_token = None
                        relogged_in = await self.login()
                if relogged_in:
                    return await self._api_request(
                        endpoint=endpoint,
                        data=data,
                        header=header,
                        method=method,
                        _retried_after_login=True,
                    )
            except CloudLoginError as e:
                _LOGGER.warning(
                    "relogin failed: endpoint=%s error=%s", endpoint, e
                )
        if code != -1:
            msg = str(response.get("msg") or "")
            self._last_error = (code, msg)
            _LOGGER.warning(
                "API error: endpoint=%s code=%s msg=%s", endpoint, code, msg
            )
        return None

    async def _get_login_id(self) -> str | None:
        data = self._make_general_data()
        data.update({"loginAccount": f"{self._account}"})
        if response := await self._api_request(
            endpoint="/v1/user/login/id/get",
            data=data,
        ):
            return response.get("loginId")
        return None

    async def login(self) -> bool:
        raise NotImplementedError

    async def get_cloud_keys(
        self, appliance_id: int, udpid: str | None = None
    ) -> dict[int, dict[str, Any]]:
        result = {}
        for method in [1, 2]:
            udp_id = udpid or self._security.get_udp_id(appliance_id, method)
            data = self._make_general_data()
            data.update({"udpid": udp_id})
            response = await self._api_request(
                endpoint="/v1/iot/secure/getToken",
                data=data,
            )
            if response and "tokenlist" in response:
                for token in response["tokenlist"]:
                    if token.get("udpId", "").lower() == udp_id.lower():
                        result[method] = {
                            "token": token["token"].lower(),
                            "key": token["key"].lower(),
                        }
        return result

    async def list_appliances(
        self,
        home_id: str | None,
    ) -> dict[int, dict[str, Any]] | None:
        raise NotImplementedError

    async def get_device_ip(self, appliance_id: int) -> str | None:
        """Return the LAN IP the appliance currently reports to the cloud."""
        return None

    async def get_project_no(self, appliance_id: int) -> str | None:
        """Return the appliance project number reported by the device status."""
        return None


class MeijuCloud(MideaCloud):
    """Meiju Cloud."""

    def __init__(
        self,
        cloud_name: str,
        session: ClientSession,
        account: str,
        password: str,
        session_file: str | Path | None = None,
    ) -> None:
        cloud_data = cast(dict[str, Any], SUPPORTED_CLOUDS[cloud_name])
        super().__init__(
            session=session,
            security=MeijuCloudSecurity(
                login_key=cloud_data["login_key"],
                iot_key=cloud_data["iot_key"],
                hmac_key=cloud_data["hmac_key"],
            ),
            app_id=cloud_data["app_id"],
            app_key=cloud_data["app_key"],
            account=account,
            password=password,
            api_url=cloud_data["api_url"],
            session_file=session_file,
        )
        self._home_group_map: dict[int, str] = {}

    def _make_general_data(self) -> dict[str, Any]:
        return {
            "src": self._app_id,
            "format": "2",
            "stamp": datetime.now(tz=UTC).strftime("%Y%m%d%H%M%S"),
            "platformId": "1",
            "deviceId": self._device_id,
            "reqId": token_hex(16),
            "uid": self._uid,
            "clientType": "1",
            "appId": self._app_id,
            "language": "en_US",
        }

    async def login(self) -> bool:
        # Reuse a persisted, still-valid session to skip the password login
        # (which is what triggers the app "new device signed in" push).
        if (session := await self._load_stored_session()) is not None:
            # The AES key decrypts appliance SNs; if it's missing/unreadable,
            # drop the file and fall through to a normal login.
            aes_key_enc = session.get("aes_key")
            aes_ok = False
            if aes_key_enc:
                try:
                    self._security.set_aes_keys(
                        self._security.aes_decrypt_with_fixed_key(aes_key_enc),
                        b"0",
                    )
                    aes_ok = True
                except (ValueError, KeyError):
                    aes_ok = False
            if aes_ok:
                self._access_token = session.get("access_token")
                self._uid = session.get("uid")
                self._iot_user_id = session.get("iot_user_id") or None
                self._token_expires_at = float(session.get("expires_at", 0) or 0)
                _LOGGER.info(
                    "reused persisted cloud session: account=%s ttl_remaining=%.0fs",
                    self._account,
                    self._token_expires_at - time.time(),
                )
                return True
            await self._invalidate_persisted_session()
        if login_id := await self._get_login_id():
            self._login_id = login_id
            stamp = datetime.now(tz=UTC).strftime("%Y%m%d%H%M%S")
            data = {
                "iotData": {
                    "clientType": 1,
                    "deviceId": self._device_id,
                    "iampwd": self._security.encrypt_iam_password(
                        self._login_id,
                        self._password,
                    ),
                    "iotAppId": self._app_id,
                    "loginAccount": self._account,
                    "password": self._security.encrypt_password(
                        self._login_id,
                        self._password,
                    ),
                    "reqId": token_hex(16),
                    "stamp": stamp,
                },
                "data": {
                    "appKey": self._app_key,
                    "deviceId": self._device_id,
                    "platform": 2,
                },
                "timestamp": stamp,
                "stamp": stamp,
            }
            if response := await self._api_request(
                endpoint="/mj/user/login",
                data=data,
            ):
                self._access_token = response["mdata"]["accessToken"]
                self._uid = (response["mdata"].get("userInfo") or {}).get("uid")
                self._iot_user_id = str(
                    response.get("iotUserId")
                    or (response["mdata"].get("userInfo") or {}).get("userId")
                    or ""
                ) or None
                # mdata.expired is a ms epoch timestamp; fall back if absent.
                expired_ms = (response.get("mdata") or {}).get("expired")
                try:
                    self._token_expires_at = (
                        float(expired_ms) / 1000.0
                        if expired_ms
                        else time.time() + TOKEN_FALLBACK_TTL
                    )
                except (TypeError, ValueError):
                    self._token_expires_at = time.time() + TOKEN_FALLBACK_TTL
                self._last_login_at = time.monotonic()
                self._security.set_aes_keys(
                    self._security.aes_decrypt_with_fixed_key(response["key"]),
                    b"0",
                )
                await self._persist_session(
                    {
                        "access_token": self._access_token,
                        "uid": self._uid,
                        "iot_user_id": self._iot_user_id,
                        "expires_at": self._token_expires_at,
                        "aes_key": response.get("key"),
                    }
                )
                return True
        # Count failed attempts as well, otherwise a rejected login would be
        # retried on every poll and keep triggering app alerts.
        self._last_login_at = time.monotonic()
        if self._last_error:
            raise CloudLoginError(self._last_error[0], self._last_error[1])
        _LOGGER.warning("login failed: account=%s device_id=%s", self._account, self._device_id)
        return False

    async def list_appliances(
        self,
        home_id: str | None,
    ) -> dict[int, dict[str, Any]] | None:
        data = {"homegroupId": home_id}
        if response := await self._api_request(
            endpoint="/v1/appliance/home/list/get",
            data=data,
        ):
            appliances = {}
            for home in response.get("homeList") or []:
                home_name = home.get("name", home.get("nickname", ""))
                home_group_id = home.get("homegroupId") or home.get("id")
                for room in home.get("roomList") or []:
                    room_name = room.get("name", room.get("nickname", ""))
                    for appliance in room.get("applianceList"):
                        try:
                            model_number = int(appliance.get("modelNumber", 0))
                        except (ValueError, TypeError):
                            model_number = 0
                        device_info = {
                            "name": appliance.get("name"),
                            "type": int(appliance.get("type"), 16),
                            "sn": (
                                self._security.aes_decrypt(appliance.get("sn"))
                                if appliance.get("sn")
                                else ""
                            ),
                            "sn8": appliance.get("sn8", "00000000"),
                            "model_number": model_number,
                            "manufacturer_code": appliance.get(
                                "enterpriseCode",
                                "0000",
                            ),
                            "model": appliance.get("productModel"),
                            "brand": appliance.get("brand", ""),
                            "online": appliance.get("onlineStatus") == "1",
                            "category": appliance.get("category", ""),
                            "smart_product_id": str(
                                appliance.get("smartProductId") or ""
                            ),
                            "home_name": home_name,
                            "room_name": room_name,
                            "home_id": home_group_id,
                            "room_id": room.get("roomId"),
                        }
                        sn8 = device_info.get("sn8")
                        if not sn8 or len(sn8) == 0:
                            device_info["sn8"] = "00000000"
                        model = device_info.get("model")
                        if not model or len(model) == 0:
                            device_info["model"] = device_info["sn8"]
                        appliances[int(appliance["applianceCode"])] = device_info
                        if home_group_id:
                            self._home_group_map[int(appliance["applianceCode"])] = home_group_id
            return appliances
        return None

    async def query_ai_climate(self, home_id: int, room_id: str) -> bool:
        """Read the Meiju room-wide AI climate manager status."""
        response = await self.app_plugin_request(
            "/jykt/rac-ai-air/room/robot/status",
            {"homeGroupId": int(home_id), "roomId": room_id},
        )
        if not isinstance(response, dict) or str(response.get("errCode")) != "0":
            raise ValueError("Could not query Meiju AI climate status")
        status = response.get("result")
        if status not in (0, 1):
            raise ValueError("Invalid Meiju AI climate status")
        return status == 1

    async def get_device_ip(self, appliance_id: int) -> str | None:
        """Query /v1/appliance/linkType/<id>; its routerIpV4 is the device IP.

        The official app calls this endpoint with GET; a POST request is
        rejected by the cloud with ``code=1000 system error``.
        """
        response = await self._api_request(
            endpoint=f"/v1/appliance/linkType/{appliance_id}",
            data=self._make_general_data(),
            method="GET",
        )
        if not response:
            return None
        network = response.get("network") or {}
        return network.get("routerIpV4") or None

    async def get_project_no(self, appliance_id: int) -> str | None:
        """Return the appliance project_no, cached from the device status.

        The project number identifies the midea app project that owns the
        device; the consumption endpoints only report data for a device when
        the request carries its own project number.
        """
        cached = self._project_no_map.get(int(appliance_id))
        if cached:
            return cached
        status = await self.get_device_status(appliance_id)
        if not isinstance(status, dict):
            return None
        value = status.get("project_no")
        if value is None:
            return None
        self._project_no_map[int(appliance_id)] = str(value)
        return str(value)

    async def get_plugin_info(
        self,
        appliance_code: int,
        device_type: int,
        sn8: str,
        model_number: str = "0",
        manufacturer_code: str = "0000",
        smart_product_id: str = "",
    ) -> dict[str, Any] | None:
        """Return the App plugin package entry of a device, or None.

        The App fetches its device UI package from
        /v1/plugin/update/getPluginV3, one appliance per request; the reply
        carries the download url and the package title (with its version).
        """
        appliance_info = {
            "appModel": sn8,
            "appEnterprise": manufacturer_code,
            "appType": f"0x{device_type:02X}",
            "applianceCode": str(appliance_code),
            "smartProductId": str(smart_product_id or ""),
            "modelNumber": model_number or "0",
            "versionCode": 0,
        }
        response = await self._api_request(
            endpoint="/v1/plugin/update/getPluginV3",
            data={
                "applianceList": json.dumps([appliance_info]),
                "iotAppId": self._app_id,
                "match": "1",
                "clientType": "1",
                "clientVersion": 201,
            },
        )
        plugins = (response or {}).get("list") or []
        expected = f"0x{device_type:02X}"
        for plugin in plugins:
            if plugin.get("appType") == expected:
                return plugin
        if plugins:
            _LOGGER.debug(
                "plugin type mismatch: device_id=%s expected=%s returned=%s",
                appliance_code,
                expected,
                [plugin.get("appType") for plugin in plugins],
            )
        return None

    async def get_cloud_keys(
        self, appliance_id: int, udpid: str | None = None
    ) -> dict[int, dict[str, Any]]:
        """Meiju Cloud /v1/iot/secure/getToken is offline (40404); use /v2 instead.

        /v2 body requires {udpid, applianceCodes, homegroupId}.
        udpid prefers the real value from the broadcast tail (discovery);
        falls back to method1/2 derivation for legacy modules.
        """
        home_group_id = self._home_group_map.get(appliance_id)
        if not home_group_id:
            home_group_id = await self._query_homegroup(appliance_id)
        if not home_group_id:
            return {}
        result = {}
        for method in [1, 2]:
            udp_id = udpid or self._security.get_udp_id(appliance_id, method)
            data = self._make_general_data()
            data.update({
                "udpid": udp_id,
                "applianceCodes": [str(appliance_id)],
                "homegroupId": home_group_id,
            })
            response = await self._api_request(
                endpoint="/v2/iot/secure/getToken",
                data=data,
            )
            if response and "tokenlist" in response:
                for token in response["tokenlist"]:
                    if token.get("udpId", "").lower() == udp_id.lower():
                        result[method] = {
                            "token": token["token"].lower(),
                            "key": token["key"].lower(),
                        }
        return result

    async def _query_homegroup(self, appliance_id: int) -> str | None:
        """Look up the device's homegroupId via /v1/appliance/home/list/get on cache miss."""
        response = await self._api_request(
            endpoint="/v1/appliance/home/list/get",
            data={"homegroupId": None},
        )
        if not response:
            return None
        for home in response.get("homeList") or []:
            home_group_id = home.get("homegroupId") or home.get("id")
            for room in home.get("roomList") or []:
                for appliance in room.get("applianceList") or []:
                    if str(appliance.get("applianceCode")) == str(appliance_id):
                        if home_group_id:
                            self._home_group_map[appliance_id] = home_group_id
                        return home_group_id
        return None

    @staticmethod
    def _thing_headers() -> dict[str, str]:
        """Headers required by Thing Model API endpoints."""
        return {
            "caller": "900",
            "call-source": "mideaApp",
            "call-module": "appPlugin",
        }

    @staticmethod
    def _thing_endpoint(alias: str) -> str:
        """Build a Thing Model endpoint with requestId and sync parameters."""
        return f"{alias}?requestId={uuid4().hex}&sync=true"

    async def _thing_api_request(
        self,
        endpoint: str,
        data: dict[str, Any] | list[Any] | None,
        header: dict[str, Any] | None = None,
        method: str = "GET",
        _retried_after_login: bool = False,
    ) -> dict | None:
        """Thing Model API request.

        Unlike _api_request, no reqId/stamp is injected into the body and
        the access token header is lowercase "accesstoken".
        """
        header = dict(header or {})
        random = str(int(time.time()))
        url = self._api_url + endpoint
        dump_data = json.dumps(data) if data is not None else ""
        sign = self._security.sign("", dump_data, random)
        header.update(
            {
                "content-type": "application/json; charset=utf-8",
                "secretVersion": "1",
                "sign": sign,
                "random": random,
            },
        )
        if self._access_token is not None:
            header.update({"accesstoken": self._access_token})
        response: dict = {"code": -1}
        try:
            async with self._api_lock:
                r = await self._session.request(
                    method,
                    url,
                    headers=header,
                    data=dump_data if data is not None else None,
                    timeout=ClientTimeout(10),
                )
                raw = await r.read()
                _LOGGER.debug(
                    "thing api: endpoint=%s method=%s data=%s response=%s",
                    endpoint,
                    method,
                    data,
                    raw,
                )
                response = json.loads(raw)
        except (TimeoutError, ClientConnectionError, json.JSONDecodeError) as e:
            _LOGGER.warning(
                "thing api request failed: endpoint=%s error=%s",
                endpoint,
                repr(e),
            )
        try:
            code = int(response.get("code", -1))
        except (TypeError, ValueError):
            code = -1
        if code == 0:
            if _retried_after_login:
                self._token_invalid_retry_count = 0
            return response
        if (
            not _retried_after_login
            and self._is_token_invalid_response(response)
        ):
            if self._token_invalid_retry_count >= TOKEN_INVALID_RELOGIN_LIMIT:
                _LOGGER.warning(
                    "thing api token invalid relogin retries exhausted: endpoint=%s retry_count=%s",
                    endpoint,
                    self._token_invalid_retry_count,
                )
                return None
            # Token rejected; drop it so login() won't resurrect it.
            await self._invalidate_persisted_session()
            relogged_in = False
            try:
                async with self._relogin_lock:
                    if self._access_token is not None:
                        relogged_in = True
                    elif self._relogin_allowed():
                        self._token_invalid_retry_count += 1
                        _LOGGER.warning(
                            "thing api token invalid, relogin and retry: endpoint=%s retry_count=%s",
                            endpoint,
                            self._token_invalid_retry_count,
                        )
                        self._access_token = None
                        relogged_in = await self.login()
                if relogged_in:
                    return await self._thing_api_request(
                        endpoint=endpoint,
                        data=data,
                        header=header,
                        method=method,
                        _retried_after_login=True,
                    )
            except CloudLoginError as e:
                _LOGGER.warning(
                    "relogin failed: endpoint=%s error=%s", endpoint, e
                )
            return None
        if code != -1:
            msg = str(response.get("msg") or "")
            self._last_error = (code, msg)
            _LOGGER.warning(
                "thing api error: endpoint=%s code=%s msg=%s",
                endpoint,
                code,
                msg,
            )
        return None

    async def app_plugin_request(
        self,
        alias: str,
        data: dict[str, Any],
        header: dict[str, Any] | None = None,
        sign_request: bool = True,
        _retried_after_login: bool = False,
    ) -> dict | None:
        """Request an App plugin endpoint through the cloud proxy.

        Plugin responses use their own envelopes (retCode/errCode/errorCode)
        instead of the standard code/data pair, so the raw JSON body is
        returned and callers interpret the result.
        """
        header = dict(header or {})
        data = with_cache_buster(data)
        random = str(int(time.time()))
        url = self._api_url + alias
        dump_data = json.dumps(data)
        header["content-type"] = "application/json"
        if sign_request:
            sign = self._security.sign("", dump_data, random)
            if sign:
                header["sign"] = sign
            header["secretVersion"] = "1"
            header["random"] = random
        if self._access_token is not None:
            # App gateway endpoints use camelCase, the H5 plugin gateways
            # use the hyphenated spelling.
            if sign_request:
                header["accessToken"] = self._access_token
            else:
                header["access-token"] = self._access_token
        if sign_request and self._uid is not None:
            header["uid"] = str(self._uid)
        else:
            header.setdefault("accept", "application/json, text/plain, */*")
            header.setdefault("origin", "https://ismart.zhinengxiyifang.cn")
            header.setdefault("referer", "https://ismart.zhinengxiyifang.cn/")

        response: Any = None
        try:
            async with self._api_lock:
                r = await self._session.request(
                    "POST",
                    url,
                    headers=header,
                    data=dump_data,
                    timeout=ClientTimeout(10),
                )
                raw = await r.read()
                status = r.status
                response = json.loads(raw)
        except (TimeoutError, ClientConnectionError, json.JSONDecodeError) as e:
            _LOGGER.warning(
                "app plugin request failed: alias=%s error=%s",
                alias,
                repr(e),
            )
            return None
        if not isinstance(response, dict):
            return None
        _LOGGER.debug(
            "app plugin response: alias=%s status=%s body=%s",
            alias,
            status,
            response,
        )
        if status != 200:
            _LOGGER.warning(
                "app plugin HTTP error: alias=%s status=%s body=%s",
                alias,
                status,
                response,
            )
            return None

        try:
            code: int | None = int(response.get("code"))
        except (TypeError, ValueError):
            code = None
        if code is not None and code != 0:
            if (
                not _retried_after_login
                and self._is_token_invalid_response(response)
            ):
                if self._token_invalid_retry_count >= TOKEN_INVALID_RELOGIN_LIMIT:
                    return None
                # Token rejected; drop it so login() won't resurrect it.
                await self._invalidate_persisted_session()
                relogged_in = False
                try:
                    async with self._relogin_lock:
                        if self._access_token is not None:
                            relogged_in = True
                        elif self._relogin_allowed():
                            self._token_invalid_retry_count += 1
                            _LOGGER.warning(
                                "app plugin token invalid, relogin and retry: alias=%s",
                                alias,
                            )
                            self._access_token = None
                            relogged_in = await self.login()
                    if relogged_in:
                        return await self.app_plugin_request(
                            alias=alias,
                            data=data,
                            header=header,
                            sign_request=sign_request,
                            _retried_after_login=True,
                        )
                except CloudLoginError as e:
                    _LOGGER.warning(
                        "relogin failed: alias=%s error=%s", alias, e
                    )
            msg = str(
                response.get("msg")
                or response.get("errMsg")
                or response.get("desc")
                or ""
            )
            self._last_error = (code, msg)
            _LOGGER.warning(
                "app plugin error: alias=%s code=%s msg=%s",
                alias,
                code,
                msg,
            )
            return None
        plugin_code = None
        for key in ("retCode", "errCode", "errorCode"):
            if key in response:
                plugin_code = response[key]
                break
        if plugin_code is not None and str(plugin_code) != "0":
            msg = str(
                response.get("desc")
                or response.get("errMsg")
                or response.get("msg")
                or ""
            )
            _LOGGER.warning(
                "app plugin error: alias=%s code=%s msg=%s",
                alias,
                plugin_code,
                msg,
            )
            return None
        if _retried_after_login:
            self._token_invalid_retry_count = 0
        return response

    async def query_thing_properties(
        self,
        appliance_code: int,
        properties: list[str] | None = None,
    ) -> dict[str, Any] | None:
        """Query device Thing Model properties (GET all / POST for a list)."""
        endpoint = self._thing_endpoint(f"/v1/thing/properties/{appliance_code}")
        response = await self._thing_api_request(
            endpoint=endpoint,
            data=None if properties is None else properties,
            header=self._thing_headers(),
            method="GET" if properties is None else "POST",
        )
        if isinstance(response, dict):
            data = response.get("data")
            return data if isinstance(data, dict) else None
        return None

    async def set_thing_properties(
        self, appliance_code: int, properties: dict[str, Any]
    ) -> bool:
        """Set device Thing Model properties (PUT)."""
        endpoint = self._thing_endpoint(f"/v1/thing/properties/{appliance_code}")
        response = await self._thing_api_request(
            endpoint=endpoint,
            data=properties,
            header=self._thing_headers(),
            method="PUT",
        )
        return isinstance(response, dict)

    async def get_specific_data(
        self, appliance_code: int, endpoint: str
    ) -> dict[str, Any] | None:
        """Fetch device-specific REST endpoint data (e.g. fish-tank sections)."""
        home_group_id = self._home_group_map.get(int(appliance_code))
        if not home_group_id:
            home_group_id = await self._query_homegroup(int(appliance_code))
        if not home_group_id:
            return None
        return await self._api_request(
            endpoint=endpoint,
            data={
                "applianceCode": str(appliance_code),
                "homegroupId": home_group_id,
            },
        )

    async def perform_thing_action(
        self,
        appliance_code: int,
        module_code: str,
        action_code: str,
        body: dict[str, Any] | None = None,
    ) -> dict | None:
        """Trigger a Thing Model action (POST /v1/thing/action/{module}/{action}/{code})."""
        alias = f"/v1/thing/action/{module_code}/{action_code}/{appliance_code}"
        return await self._thing_api_request(
            endpoint=self._thing_endpoint(alias),
            data=body or {},
            header=self._thing_headers(),
            method="POST",
        )

    async def get_device_status(
        self,
        appliance_code: int,
        query: dict[str, Any] | None = None,
    ) -> dict | None:
        """Query device status via the cloud Lua endpoint (/mjl/v1/device/status/lua/get)."""
        data = {
            "applianceCode": str(appliance_code),
            "command": {"query": query or {}},
        }
        return await self._api_request(
            endpoint="/mjl/v1/device/status/lua/get",
            data=data,
        )

    async def send_device_control(
        self,
        appliance_code: int,
        control: dict[str, Any],
        status: dict[str, Any] | None = None,
    ) -> bool:
        """Send a Lua control command (/mjl/v1/device/lua/control).

        The cloud runs the same Lua script as the LAN device, so `control`
        uses the LAN status keys. `status` carries the current state for the
        script to apply before the control delta.
        """
        command: dict[str, Any] = {"control": control}
        if status:
            command["status"] = status
        data = {
            "applianceCode": str(appliance_code),
            "command": command,
        }
        response = await self._api_request(
            endpoint="/mjl/v1/device/lua/control",
            data=data,
        )
        return response is not None

def get_midea_cloud(
    cloud_name: str,
    session: ClientSession,
    account: str,
    password: str,
) -> MideaCloud:
    if cloud_name not in SUPPORTED_CLOUDS:
        raise ElementMissing(f"Unsupported Cloud specified: {cloud_name}")

    cloud_data = cast(dict[str, Any], SUPPORTED_CLOUDS[cloud_name])
    return cast(
        MideaCloud,
        globals()[cloud_data["class_name"]](
            cloud_name=cloud_name,
            session=session,
            account=account,
            password=password,
        ),
    )

# A compromised cloud response could hand us an attacker-controlled URL. Midea
# serves Lua from many official CDN hosts, so pinning specific hostnames would
# break devices whose script lives on an unlisted origin. Instead we accept any
# public http(s) origin and refuse private, loopback, link-local or reserved
# targets, which blocks SSRF while staying compatible with every official CDN.
# Hard cap on downloaded Lua size to prevent memory-exhaustion DoS.
LUA_DOWNLOAD_MAX_BYTES = 1 * 1024 * 1024

def _is_global_ip(host: str) -> bool:
    """Return True if host is a single global (public) IP address."""
    try:
        return ipaddress.ip_address(host).is_global
    except ValueError:
        return False

async def _is_public_download_url(url: str) -> bool:
    """Return True if url is http(s) and resolves only to public addresses."""
    try:
        parsed = urlparse(url)
    except (TypeError, ValueError):
        return False
    if parsed.scheme not in ("http", "https"):
        return False
    host = parsed.hostname
    if not host:
        return False
    try:
        port = parsed.port or (443 if parsed.scheme == "https" else 80)
    except ValueError:
        return False
    try:
        infos = await asyncio.get_running_loop().getaddrinfo(host, port)
    except (OSError, UnicodeError):
        return False
    addresses = {info[4][0] for info in infos}
    return bool(addresses) and all(_is_global_ip(addr) for addr in addresses)

async def download_lua_file(hass, access_token: str, sn: str, device_type: int, mf_code: str, model_number: str = "0") -> tuple[bool, str]:
    """Download and process Lua file from cloud.

    Returns:
        tuple[bool, str]: (success, lua_content)
    """
    # Reuse the Meiju Cloud keys defined in SUPPORTED_CLOUDS to avoid duplication.
    meiju_cloud = cast(dict[str, Any], SUPPORTED_CLOUDS["Meiju Cloud"])
    iot_key = meiju_cloud["iot_key"]
    hmac_key = meiju_cloud["hmac_key"]

    lua_data = {
        "applianceSn": sn,
        "applianceType": f"0x{device_type:X}",
        "applianceMFCode": mf_code,
        "version": "0",
        "iotAppId": "900",
        "modelNumber": model_number or "0",
        "reqId": token_hex(16),
        "stamp": datetime.now(tz=UTC).strftime("%Y%m%d%H%M%S"),
    }

    # Build request
    json_data = json.dumps(lua_data, separators=(',', ':'))
    random = str(int(time.time()))

    # Sign
    msg = iot_key + json_data + random
    sign = hmac.new(hmac_key.encode("ascii"), msg.encode("ascii"), hashlib.sha256).hexdigest()

    # Build headers
    headers = {
        "content-type": "application/json; charset=utf-8",
        "secretVersion": "1",
        "accesstoken": access_token,
    }
    headers["random"] = random
    headers["sign"] = sign

    _LOGGER.debug("lua download request: %s", lua_data)

    # Send request
    api_url = "https://mp-prod.smartmidea.net/mas/v5/app/proxy?alias=/v1/appliance/protocol/lua/luaGet"

    try:
        async with ClientSession() as session:
            async with session.post(api_url, headers=headers, data=json_data, timeout=30) as response:
                result = await response.json()

                _LOGGER.debug("lua download response: %s", result)

                if str(result.get("code")) == "0" and "data" in result:
                    data_section = result["data"]
                    if "url" in data_section:
                        lua_url = data_section["url"]

                        # SECURITY: refuse private/loopback/link-local targets so
                        # a compromised cloud response cannot drive SSRF.
                        if not await _is_public_download_url(lua_url):
                            _LOGGER.error(
                                "lua download rejected: not a public http(s) origin (device=%s, type=0x%X, url=%s)",
                                sn, device_type, lua_url,
                            )
                            return False, ""

                        # Download Lua file content with a hard size cap to
                        # prevent memory-exhaustion from an oversized response.
                        # Redirects are refused so a public URL cannot bounce
                        # the request to an internal address.
                        async with session.get(lua_url, timeout=30, allow_redirects=False) as lua_response:
                            if lua_response.status == 200:
                                # StreamReader.read(n) may return a single
                                # chunk before EOF for streamed responses,
                                # which truncated the file and broke hex
                                # decoding. Loop until EOF or the size cap.
                                raw_chunks: list[bytes] = []
                                remaining = LUA_DOWNLOAD_MAX_BYTES + 1
                                while remaining > 0:
                                    chunk = await lua_response.content.read(remaining)
                                    if not chunk:
                                        break
                                    raw_chunks.append(chunk)
                                    remaining -= len(chunk)
                                raw_bytes = b"".join(raw_chunks)
                                if len(raw_bytes) > LUA_DOWNLOAD_MAX_BYTES:
                                    _LOGGER.error(
                                        "lua download rejected: response too large (%d bytes, limit %d, device=%s)",
                                        len(raw_bytes), LUA_DOWNLOAD_MAX_BYTES, sn,
                                    )
                                    return False, ""
                                lua_content = raw_bytes.decode("utf-8", errors="ignore")

                                # Audit log: origin, size and content hash so a
                                # later misbehaving device can be traced to the
                                # exact script it loaded.
                                content_hash = hashlib.sha256(raw_bytes).hexdigest()[:16]
                                _LOGGER.info(
                                    "lua downloaded: device=%s type=0x%X host=%s size=%d sha256=%s",
                                    sn, device_type, urlparse(lua_url).hostname,
                                    len(raw_bytes), content_hash,
                                )

                                # Decrypt and process Lua code
                                from .lua import decrypt_lua_code
                                formatted_lua = decrypt_lua_code(lua_content)
                                if not formatted_lua:
                                    _LOGGER.error(
                                        "lua download rejected: decryption failed (device=%s, type=0x%X)",
                                        sn, device_type,
                                    )
                                    return False, ""

                                # Remove local bit = require("bit")
                                modified = formatted_lua.replace('local bit = require("bit")', '')

                                # Add local bit = require "bit" at the beginning
                                modified = 'local bit = require "bit".bit\n' + modified

                                # T0xAC (Air Conditioner) specific modifications
                                if device_type == 0xAC:
                                    # Add group_data_five support for querying indoor humidity via 0x45 message
                                    modified = modified.replace(
                                        'if (queryType =="group_data_zero" or queryType=="group_data_four"',
                                        'if (queryType =="group_data_zero" or queryType=="group_data_four" or queryType=="group_data_five"'
                                    )

                                    modified = modified.replace(
                                        'if(queryType == "group_data_four") then 				bodyBytes[3] = 0x41 			end',
                                        'if(queryType == "group_data_one") then 				bodyBytes[3] = 0x41 			end'
                                    )

                                    modified = modified.replace(
                                        'if(queryType == "group_data_four") then 				bodyBytes[3] = 0x44 			end',
                                        'if(queryType == "group_data_four") then 				bodyBytes[3] = 0x44 			end 			if(queryType == "group_data_five") then 				bodyBytes[3] = 0x45 			end'
                                    )

                                    modified = modified.replace(
                                        'if(messageBytes[3] == 0x44) then',
                                        'if(messageBytes[3] == 0x45) then 			keyP["indoor_humidity"] = messageBytes[4] 			end 			if(messageBytes[3] == 0x44) then'
                                    )

                                    # Add group_data_two / group_data_seven queries (0x42 / 0x47)
                                    modified = modified.replace(
                                        'or queryType=="group_data_five"',
                                        'or queryType=="group_data_five" or queryType=="group_data_two" or queryType=="group_data_seven"'
                                    )

                                    modified = modified.replace(
                                        'if(queryType == "group_data_five") then 				bodyBytes[3] = 0x45 			end',
                                        'if(queryType == "group_data_five") then 				bodyBytes[3] = 0x45 			end'
                                        ' 			if(queryType == "group_data_two") then 				bodyBytes[3] = 0x42 			end'
                                        ' 			if(queryType == "group_data_seven") then 				bodyBytes[3] = 0x47 			end'
                                    )

                                    # Parse group 1 (0x41 compressor/refrigerant), group 2 (0x42 fan/pump),
                                    # group 7 (0x47 compressor power) responses in the 0xC1 frame.
                                    modified = modified.replace(
                                        'if(messageBytes[3] == 0x45) then 			keyP["indoor_humidity"] = messageBytes[4] 			end',
                                        'if(messageBytes[3] == 0x45) then 			keyP["indoor_humidity"] = messageBytes[4] 			end'
                                        ' 			if(messageBytes[3] == 0x41) then'
                                        ' 				keyP["t2_temp"] = (messageBytes[11] - 30) / 2'
                                        ' 				keyP["condenser_temperature"] = (messageBytes[12] - 50) / 2'
                                        ' 				keyP["discharge_pipe_temperature"] = messageBytes[14]'
                                        ' 				keyP["compressor_frequency"] = messageBytes[4]'
                                        ' 				keyP["target_compressor_frequency"] = messageBytes[5]'
                                        ' 				keyP["compressor_current"] = messageBytes[7]'
                                        ' 				keyP["compressor_voltage"] = messageBytes[8]'
                                        ' 			end'
                                        ' 			if(messageBytes[3] == 0x42) then'
                                        ' 				keyP["target_indoor_fan_speed"] = messageBytes[4] * 8'
                                        ' 				keyP["indoor_fan_speed"] = messageBytes[5] * 8'
                                        ' 				keyP["water_pump_running"] = bit.rshift(bit.band(messageBytes[8], 0x10), 4)'
                                        ' 			end'
                                        ' 			if(messageBytes[3] == 0x47) then'
                                        ' 				keyP["compressor_power"] = messageBytes[10] + bit.lshift(messageBytes[11], 8)'
                                        ' 			end'
                                    )

                                    # dataToJson only emits fields it copies from keyP into the
                                    # streams output table. The group 1/2/7 values are parsed into
                                    # keyP above, so mirror the native t2_temp copy to actually
                                    # emit them in the status JSON (otherwise they stay unknown).
                                    modified = modified.replace(
                                        'if(keyP["current_time_power"] ~= nil) then 		streams["current_time_power"] = keyP["current_time_power"] 	end',
                                        'if(keyP["current_time_power"] ~= nil) then 		streams["current_time_power"] = keyP["current_time_power"] 	end'
                                        ' if (keyP["compressor_frequency"] ~= nil) then streams["compressor_frequency"] = keyP["compressor_frequency"] end'
                                        ' if (keyP["target_compressor_frequency"] ~= nil) then streams["target_compressor_frequency"] = keyP["target_compressor_frequency"] end'
                                        ' if (keyP["compressor_current"] ~= nil) then streams["compressor_current"] = keyP["compressor_current"] end'
                                        ' if (keyP["compressor_voltage"] ~= nil) then streams["compressor_voltage"] = keyP["compressor_voltage"] end'
                                        ' if (keyP["condenser_temperature"] ~= nil) then streams["condenser_temperature"] = keyP["condenser_temperature"] end'
                                        ' if (keyP["discharge_pipe_temperature"] ~= nil) then streams["discharge_pipe_temperature"] = keyP["discharge_pipe_temperature"] end'
                                        ' if (keyP["indoor_fan_speed"] ~= nil) then streams["indoor_fan_speed"] = keyP["indoor_fan_speed"] end'
                                        ' if (keyP["target_indoor_fan_speed"] ~= nil) then streams["target_indoor_fan_speed"] = keyP["target_indoor_fan_speed"] end'
                                        ' if (keyP["water_pump_running"] ~= nil) then streams["water_pump_running"] = keyP["water_pump_running"] end'
                                        ' if (keyP["compressor_power"] ~= nil) then streams["compressor_power"] = keyP["compressor_power"] end'
                                    )

                                # Fix Lua 5.1 # operator on 0-indexed tables for T0xCA.
                                # bodyBytes is built as {[0]=b0, [1]=b1, ...} but Lua 5.1's #
                                # only counts keys starting from 1, so # returns length-1,
                                # causing binToModel to return nil for short messages.
                                if device_type == 0xCA:
                                    modified = modified.replace(
                                        'if (#binData < ',
                                        'if ((function(t) local c=0; for _ in pairs(t) do c=c+1 end return c end)(binData) < '
                                    )

                                # Fix tonumber error when db_error_code is nil for T0xD9
                                if device_type == 0xD9:
                                    modified = modified.replace(
                                        'if (tonumber(tb["db_error_code"], 16) ~= 0)',
                                        'if (tb["db_error_code"] and tonumber(tb["db_error_code"], 16) ~= 0)'
                                    )

                                # Modify dataType check for T0xFB
                                if device_type == 0xFB:
                                    modified = modified.replace(
                                        'if ((dataType ~= 0x02) and (dataType ~= 0x03) and (dataType ~= 0x04)) then         return nil     end',
                                        ''
                                    )

                                modified = modified.replace("\r\n", "\n")
                                return True, modified
                            else:
                                _LOGGER.error("lua file download failed: HTTP %s", lua_response.status)
                    else:
                        _LOGGER.error("lua download: no URL in response")
                else:
                    _LOGGER.error("lua download API failed: %s", result)
    except Exception as e:
        _LOGGER.error("lua download error: %s", e)

    return False, ""

def get_plugin_file_path(hass_config_dir: str, device_type: int, sn8: str = "") -> Path:
    """Get the cache path of a device plugin, mirroring the Lua naming scheme."""
    base = f"T0x{device_type:02X}"
    name = f"{base}_{sn8}.zip" if sn8 else f"{base}.zip"
    return Path(hass_config_dir) / PLUGIN_DEVICE_PATH / name

def _write_plugin_file(file_path: Path, content: bytes) -> Path:
    """Write the plugin package, creating parent directories if needed."""
    file_path.parent.mkdir(parents=True, exist_ok=True)
    file_path.write_bytes(content)
    return file_path

async def ensure_plugin_file(
    hass,
    cloud,
    appliance_code: int,
    device_type: int,
    sn8: str = "",
    model_number: str = "0",
    manufacturer_code: str = "0000",
    smart_product_id: str = "",
) -> Path | None:
    """Download and cache the App plugin package of a device.

    Returns the cached path, or None when the cloud offers no package for this
    appliance. Every failure is swallowed: the plugin is only used for model
    adaptation, so it must never break discovery or setup.
    """
    if not device_type:
        return None
    file_path = get_plugin_file_path(hass.config.config_dir, device_type, sn8)
    if file_path.exists() and file_path.stat().st_size:
        return file_path

    plugin = await cloud.get_plugin_info(
        appliance_code,
        device_type,
        sn8,
        model_number,
        manufacturer_code,
        smart_product_id,
    )
    if not plugin:
        _LOGGER.debug("plugin not offered: device_id=%s type=0x%02X", appliance_code, device_type)
        return None

    url = plugin.get("url")
    if not url or not await _is_public_download_url(url):
        _LOGGER.warning("plugin url rejected: not a public http(s) origin (device_id=%s url=%s)", appliance_code, url)
        return None

    try:
        session = async_get_clientsession(hass)
        async with session.get(url, timeout=30, allow_redirects=False) as response:
            if response.status != 200:
                _LOGGER.warning("plugin download failed: device_id=%s HTTP %s", appliance_code, response.status)
                return None
            content = await response.read()
    except Exception as e:
        _LOGGER.warning("plugin download error: device_id=%s error=%s", appliance_code, e)
        return None

    if not content:
        _LOGGER.warning("plugin download empty: device_id=%s url=%s", appliance_code, url)
        return None

    written = await hass.async_add_executor_job(_write_plugin_file, file_path, content)
    _LOGGER.info(
        "plugin downloaded: device_id=%s path=%s title=%s size=%d",
        appliance_code,
        written,
        plugin.get("title"),
        len(content),
    )
    return written
