"""Midea Smart Home Device Controller."""

import socket
import json
import struct
import threading
import logging
import time
from collections.abc import Callable
from typing import Any, Optional

from .security import LocalSecurity
from .packet_builder import PacketBuilder
from .exceptions import CannotAuthenticate, DataUnexpectedLength, MessageWrongFormat
from .lua import MideaCodec
from .extras import DeviceLogicHandler
from .expression import ExpressionEvaluator
from .logger import device_logger

_LOGGER = logging.getLogger(__name__)

INITIAL_RETRY_DELAY = 1.0
MAX_RETRY_DELAY = 30.0
RETRY_MULTIPLIER = 2.0
CONNECTION_TIMEOUT = 10
SOCKET_TIMEOUT = 10
HEARTBEAT_INTERVAL = 10
MIN_MSG_LENGTH = 56
_LINGER_TIMEOUT = 2
_SKIP_KEYS = frozenset({'data_type', 'bucket', 'category', 'version'})
# Suffix appended to per-drum status keys for each declared D9 drum.
_D9_DRUM_SUFFIXES = {"left": "_l", "right": "_r", "bottom": "_b"}


class DeviceController(threading.Thread):
    """Low-level controller for Midea smart devices.

    This class manages the socket connection and raw protocol communication.
    """

    def __init__(
        self,
        device_id: int,
        ip_address: str,
        port: int,
        token: str,
        key: str,
        codec: MideaCodec,
        protocol: int = 3,
        device_name: str = "",
    ):
        threading.Thread.__init__(self)
        self._device_id = device_id
        self._device_name = device_name or "unknown"
        self._logger = device_logger(_LOGGER, self._device_name, device_id)
        self._ip = ip_address
        self._port = port
        self._token = token
        self._key = key
        self._codec = codec
        self._protocol = protocol
        self._security: Optional[LocalSecurity] = None
        self._sock: Optional[socket.socket] = None
        self._lock = threading.Lock()
        self._connected = False
        self._last_connect_attempt: float = 0
        self._retry_delay: float = INITIAL_RETRY_DELAY
        self._connection_errors: int = 0
        self._buffer = b""
        self._updates: list[Callable[[dict[str, Any]], None]] = []
        self._is_run = False
        self._stop_event = threading.Event()
        self._available = False
        self._previous_heartbeat: float = 0.0
        self._pending_poll_location: Optional[int] = None
        self._skip_initial_refresh: bool = False
        self.name = f"MideaConnection-{device_id}"

    @property
    def device_id(self) -> int:
        return self._device_id

    @property
    def ip(self) -> str:
        return self._ip

    @property
    def connected(self) -> bool:
        return self._connected

    @property
    def protocol(self) -> int:
        return self._protocol

    @property
    def available(self) -> bool:
        return self._available

    def register_update(self, update: Callable[[dict[str, Any]], None]) -> None:
        self._updates.append(update)

    def remove_update(self, update: Callable[..., None]) -> None:
        self._updates.remove(update)

    def update_all(self, status: dict[str, Any], poll_location: Optional[int] = None) -> None:
        self._logger.debug("status update: %s", status)
        for update in tuple(self._updates):
            try:
                update(status, poll_location=poll_location)
            except Exception as e:
                self._logger.error("update callback failed: %s", e)

    def set_available(self, available: bool = True) -> None:
        self._available = available
        self.update_all({"available": self.available})

    def set_skip_initial_refresh(self, skip: bool = True) -> None:
        self._skip_initial_refresh = skip

    def open(self) -> None:
        if not self._is_run:
            self._is_run = True
            self._stop_event.clear()
            threading.Thread.start(self)

    def close(self) -> None:
        self._is_run = False
        self._stop_event.set()
        self._close_socket()
        if self.is_alive():
            self.join(timeout=3.0)

    def _close_socket(self) -> None:
        self._buffer = b""
        self._connected = False
        sock = self._sock
        self._sock = None
        if sock:
            try:
                # Enable linger so close() blocks briefly to ensure the
                # TCP FIN packet is actually sent to the device.
                linger = struct.pack('ii', 1, _LINGER_TIMEOUT)
                sock.setsockopt(socket.SOL_SOCKET, socket.SO_LINGER, linger)
            except OSError:
                pass
            try:
                sock.shutdown(socket.SHUT_RDWR)
            except OSError:
                pass
            try:
                sock.close()
            except OSError:
                pass

    def connect(self) -> bool:
        with self._lock:
            return self._connect_internal()

    def _connect_internal(self) -> bool:
        current_time = time.time()
        self._last_connect_attempt = current_time

        self._close_socket()

        try:
            self._security = LocalSecurity()
            self._sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            self._sock.settimeout(CONNECTION_TIMEOUT)
            self._sock.connect((self._ip, self._port))

            if self._protocol == 3 and self._token and self._key:
                handshake = self._security.encode_8370(bytes.fromhex(self._token), 0x0)
                if self._sock is None:
                    return False
                self._sock.send(handshake)
                response = self._sock.recv(256)

                if len(response) < 72:
                    self._logger.debug("handshake raw response: len=%d hex=%s", len(response), response.hex())
                    raise DataUnexpectedLength(f"Response too short: {len(response)}")

                auth_data = response[8:72]
                self._security.tcp_key(auth_data, bytes.fromhex(self._key))

            if self._sock is None:
                return False

            self._sock.settimeout(SOCKET_TIMEOUT)
            self._connected = True
            self._update_retry_delay(True)
            self._logger.debug("connected: protocol=V%s", self._protocol)
            return True

        except (socket.timeout, socket.error, OSError) as e:
            self._logger.debug("connection failed: %s", e)
        except (CannotAuthenticate, DataUnexpectedLength, MessageWrongFormat) as e:
            self._logger.debug("auth failed: %s", e)
        except ValueError as e:
            self._logger.debug("invalid token/key: %s", e)
        except AttributeError as e:
            self._logger.debug("socket closed during connect: %s", e)

        self._update_retry_delay(False)
        self._connected = False
        return False

    def _update_retry_delay(self, success: bool):
        if success:
            self._retry_delay = INITIAL_RETRY_DELAY
            self._connection_errors = 0
        else:
            self._connection_errors += 1
            if self._connection_errors > 100:
                self._connection_errors = 100
            try:
                self._retry_delay = min(
                    INITIAL_RETRY_DELAY * (RETRY_MULTIPLIER ** self._connection_errors),
                    MAX_RETRY_DELAY
                )
            except OverflowError:
                self._retry_delay = MAX_RETRY_DELAY

    def _fetch_v2_message(self, msg: bytes) -> tuple[list, bytes]:
        result = []
        while len(msg) > 0:
            factual_msg_len = len(msg)
            if factual_msg_len < 6:
                break
            alleged_msg_len = msg[4] + (msg[5] << 8)
            if factual_msg_len >= alleged_msg_len:
                result.append(msg[:alleged_msg_len])
                msg = msg[alleged_msg_len:]
            else:
                break
        return result, msg

    def _parse_message(self, msg: bytes) -> bool:
        try:
            if self._protocol == 3:
                messages, self._buffer = self._security.decode_8370(self._buffer + msg)
            else:
                messages, self._buffer = self._fetch_v2_message(self._buffer + msg)

            if len(messages) == 0:
                return False

            for message in messages:
                if message == b"ERROR":
                    return False

                if len(message) > MIN_MSG_LENGTH:
                    payload_len = message[4] + (message[5] << 8) - 56
                    payload_type = message[2] + (message[3] << 8)

                    if payload_type not in [0x1001, 0x0001]:
                        cryptographic = bytes(message[40:-16])
                        if payload_len % 16 == 0:
                            decrypted = self._security.aes_decrypt(cryptographic)
                            receive_time = time.time()
                            status = self._codec.decode_status(decrypted.hex())
                            if status:
                                device_type_hex = hex(self._codec._device_type) if hasattr(self._codec, '_device_type') else 'unknown'
                                self._logger.debug("status received: type=%s time=%.3f %s", device_type_hex, receive_time, status)
                                # Only 03db poll responses consume the pending
                                # poll location; a 04db push arriving between
                                # query and response must not steal it (it
                                # would be dropped by the data_type check and
                                # the real response would lose its location).
                                poll_location = None
                                if status.get('data_type') == '03db':
                                    poll_location = self._pending_poll_location
                                    self._pending_poll_location = None
                                self.update_all(status, poll_location=poll_location)
            return True
        except Exception as e:
            self._logger.error("message parse failed: %s", e)
            return False

    def refresh_status(self, query: Optional[dict] = None) -> None:
        query_hex = self._codec.build_query(query)
        if query_hex:
            self._send_message(query_hex, query=True)

    def send_poll_query(self, location: int) -> None:
        self._pending_poll_location = location
        query = {"query_type": "db", "db_location": location}
        query_hex = self._codec.build_query(query)
        if query_hex:
            self._send_message(query_hex, query=True)

    def _send_message(self, data_hex: str, query: bool = False) -> None:
        sock = self._sock
        if not sock or not self._connected:
            return

        try:
            data_bytes = bytes.fromhex(data_hex)
            packet = PacketBuilder(self._device_id, data_bytes).finalize()

            if self._protocol == 3:
                encrypted = self._security.encode_8370(bytes(packet), 0x6)
                sock.send(encrypted)
            else:
                sock.send(packet)
        except (socket.error, OSError, AttributeError) as e:
            self._logger.debug("send failed: %s", e)
            self._close_socket()

    def _send_heartbeat(self) -> None:
        sock = self._sock
        if sock and self._connected:
            try:
                msg = PacketBuilder(self._device_id, bytearray([0x00])).finalize(msg_type=0)
                if self._protocol == 3:
                    encrypted = self._security.encode_8370(msg, 0x6)
                    sock.send(encrypted)
                else:
                    sock.send(msg)
            except (socket.error, OSError, AttributeError):
                self._close_socket()

    def _check_heartbeat(self, now: float) -> None:
        if now - self._previous_heartbeat >= HEARTBEAT_INTERVAL:
            self._send_heartbeat()
            self._previous_heartbeat = now

    def _connect_loop(self) -> None:
        while self._is_run:
            if self._sock is not None:
                break
            if self._connect_internal():
                self._logger.info("connection established, querying status")
                self.set_available(True)
                if not self._skip_initial_refresh:
                    self.refresh_status()
                break
            self._close_socket()
            self._logger.warning("connect retry: delay=%.1fs errors=%d", self._retry_delay, self._connection_errors)
            # Interruptible wait so close() can stop the thread immediately
            self._stop_event.wait(self._retry_delay)

    def run(self) -> None:
        while self._is_run:
            self._connect_loop()

            timeout_counter = 0
            start = time.time()
            self._previous_heartbeat = start

            while self._is_run:
                try:
                    sock = self._sock
                    if not sock:
                        raise OSError("Socket is None")

                    now = time.time()
                    self._check_heartbeat(now)

                    sock.settimeout(SOCKET_TIMEOUT)
                    msg = sock.recv(512)

                    if len(msg) == 0:
                        raise ConnectionResetError("Connection closed by peer")

                    if self._parse_message(msg):
                        timeout_counter = 0

                except socket.timeout:
                    timeout_counter += 1
                    if timeout_counter >= 12:
                        self._logger.debug("heartbeat timeout")
                        self._close_socket()
                        self.set_available(False)
                        break

                except (socket.error, OSError, ConnectionResetError) as e:
                    if not self._is_run:
                        break
                    self._logger.debug("connection error: %s", e)
                    self._close_socket()
                    self.set_available(False)
                    break

                except AttributeError as e:
                    if not self._is_run:
                        break
                    self._logger.debug("socket closed: %s", e)
                    self._close_socket()
                    self.set_available(False)
                    break

                except Exception as e:
                    self._logger.error("unexpected error: %s", e)
                    self._close_socket()
                    self.set_available(False)
                    break

    def send_control(
        self,
        attr: str | dict,
        value: str | int | float | bool | None = None,
        current_status: Optional[dict] = None
    ) -> dict:
        if isinstance(attr, dict):
            control = attr
        else:
            control = {attr: value}
        control_hex = self._codec.build_control(control, current_status)
        _LOGGER.debug("[device] send control: %s -> %s", control, control_hex)
        if not control_hex:
            return {}
        self._send_message(control_hex)
        return control


class MideaDevice:
    """High-level Midea device wrapper.

    Handles device initialization, state management, logic application,
    and control execution.
    """

    def __init__(
        self,
        device_id: int,
        device_type: int,
        ip_address: str,
        port: int,
        token: str,
        key: str,
        protocol: int,
        model: str,
        subtype: int,
        sn: str,
        sn8: str,
        lua_file: str,
        lua_common_dir: str,
        device_name: str,
        calculate_config: Optional[dict] = None,
        centralized: Optional[list[str]] = None,
        default_values: Optional[dict] = None,
        category: str = "",
        enable_polling: bool = False,
        polling_interval: int = 30,
        initial_query: Optional[list] = None,
        polling_query: Optional[list] = None,
        drum_locations: Optional[dict] = None,
        control_type: Optional[str] = None,
    ):
        self._device_id = device_id
        self._device_type = device_type
        self._default_values = default_values or {}
        self._centralized = list(centralized) if isinstance(centralized, (list, tuple, set)) else []
        self._enable_polling = enable_polling
        if device_type == 0xD9:
            # D9 poll thread: per-drum refresh interval between 1 and 5 seconds
            self._polling_interval = max(1.0, min(5.0, float(polling_interval)))
        else:
            # Ensure polling_interval is between 1 and 30 seconds
            self._polling_interval = max(1, min(30, int(polling_interval)))
        # Store initial_query for initial status queries
        self._initial_query = initial_query or []
        # Store polling_query for periodic polling
        self._polling_query = polling_query or []
        # D9 polling device flag (only meaningful for T0xD9)
        self._d9_polling_device = False
        # D9 raw drum ids per model (most: left=1/right=2, some: 3/4); canonical
        # 1/2 translate to raw on control. Three-drum models also declare
        # "bottom". Declared order is preserved for poll cycling.
        loc_map = drum_locations or {}
        self._d9_drum_locations = {
            name: int(value) for name, value in loc_map.items()
        }
        # Legacy defaults for mappings that don't declare drum locations.
        self._d9_drum_locations.setdefault("left", 1)
        self._d9_drum_locations.setdefault("right", 2)
        # Three-drum models (bottom + left + right) are push-driven: 04db
        # pushes carry runtime state and the poll thread only seeds once.
        self._d9_push_driven = {"bottom", "left", "right"} <= set(self._d9_drum_locations)
        # D9 alternate polling toggled by db_power from 04db push / 03db poll.
        # Defaults to True so the first poll cycle queries both drums and
        # populates initial status for the right drum; corrected by db_power
        # once the first 03db/04db response arrives.
        self._d9_alternate_polling = True

        # Initialize Logic Handler
        self._logic_handler = DeviceLogicHandler(
            device_type, device_name, drum_locations=self._d9_drum_locations, control_type=control_type
        )

        # Initialize Expression Evaluator
        self._expression_evaluator = ExpressionEvaluator(calculate_config)

        # Initialize Codec
        self._codec = MideaCodec(
            lua_file,
            lua_common_dir,
            sn=sn,
            subtype=subtype,
            device_type=device_type,
            sn8=sn8,
            category=category
        )

        # Initialize Controller
        self._controller = DeviceController(
            device_id=device_id,
            ip_address=ip_address,
            port=port,
            token=token,
            key=key,
            codec=self._codec,
            protocol=protocol,
            device_name=device_name,
        )
        self._device_name = device_name or "unknown"
        self._logger = device_logger(_LOGGER, self._device_name, device_id)

        self._data = {}
        self._available = False
        self._last_available_time: float = 0.0
        self._pending_unavailable = False
        self._unavailable_delay = 5.0
        self._unavailable_timer: Optional[threading.Timer] = None
        self._recent_controls = {}  # {attr: (value, timestamp)}
        self._control_timeout = 5.0
        self._control_hold = 5.0 if self._centralized else 1.0
        self._callbacks = []
        self._poll_thread: Optional[threading.Thread] = None
        self._poll_run = False
        self._attribute_poll_thread: Optional[threading.Thread] = None
        self._attribute_poll_run = False

        # Register controller update callback
        self._controller.register_update(self._on_device_update)

        if device_type == 0xD9:
            # Initial_query contains only one of da/db/dc) use the dedicated poll thread.
            # two or more of da/db/dc) rely on push updates.
            initial_keys = set()
            for q in self._initial_query:
                if isinstance(q, set):
                    initial_keys |= q
                elif isinstance(q, dict):
                    initial_keys |= set(q.keys())
            self._d9_polling_device = len(initial_keys) <= 1
            if self._d9_polling_device:
                self._controller.set_skip_initial_refresh(True)
                self._start_poll_thread()
        elif self._enable_polling:
            self._start_attribute_poll_thread()

    @property
    def device_id(self):
        return self._device_id

    @property
    def available(self):
        return self._available

    def _mark_unavailable(self):
        """Called by timer after unavailable_delay to mark device as unavailable."""
        if self._pending_unavailable and not self._available:
            return
        if self._pending_unavailable:
            self._available = False
            self._pending_unavailable = False
            self._notify_update()

    @property
    def data(self):
        return self._data

    @property
    def controller(self):
        return self._controller

    def open(self):
        self._controller.open()

    def close(self):
        if self._unavailable_timer is not None:
            self._unavailable_timer.cancel()
            self._unavailable_timer = None
        self._stop_poll_thread()
        self._stop_attribute_poll_thread()
        self._controller.close()

    def _start_poll_thread(self):
        if self._poll_thread is not None:
            return
        self._poll_run = True
        self._poll_thread = threading.Thread(target=self._poll_loop, daemon=True)
        self._poll_thread.start()

    def _stop_poll_thread(self):
        self._poll_run = False
        if self._poll_thread is not None:
            self._poll_thread.join(timeout=2.0)
            self._poll_thread = None

    def _poll_loop(self):
        while self._poll_run:
            if self._controller.connected:
                try:
                    if self._d9_push_driven:
                        # Seed each drum once, then stop: runtime state comes
                        # from 04db pushes. Fixed 1s gap leaves room for each
                        # response before the next query overwrites it.
                        for location in self._d9_drum_locations.values():
                            self._logger.debug("d9 seed query: db_location=%s", location)
                            self._controller.send_poll_query(location)
                            time.sleep(1.0)
                            if not self._poll_run:
                                break
                        self._logger.debug(
                            "d9 startup poll cycle complete: drums=%s "
                            "(push-driven, thread exiting)",
                            self._d9_drum_locations,
                        )
                        break
                    if self._d9_alternate_polling:
                        # Power on: cycle through every declared drum per cycle
                        interval = float(self._polling_interval)
                        gap = interval / len(self._d9_drum_locations)
                        for location in self._d9_drum_locations.values():
                            self._controller.send_poll_query(location)
                            time.sleep(gap)
                            if not self._poll_run:
                                break
                    else:
                        # Power off: device pushes 04db on power change,
                        # no need to poll; idle until woken by push update
                        time.sleep(float(self._polling_interval))
                except Exception as e:
                    self._logger.debug("poll query error: %s", e)
            else:
                time.sleep(1.0)

    def _start_attribute_poll_thread(self):
        """Start polling thread for specific attributes."""
        if self._attribute_poll_thread is not None:
            return
        self._attribute_poll_run = True
        self._logger.info(
            "attribute poll started: interval=%ds",
            self._polling_interval
        )
        self._attribute_poll_thread = threading.Thread(target=self._attribute_poll_loop, daemon=True)
        self._attribute_poll_thread.start()

    def _stop_attribute_poll_thread(self):
        """Stop attribute polling thread."""
        self._attribute_poll_run = False
        if self._attribute_poll_thread is not None:
            self._attribute_poll_thread.join(timeout=2.0)
            self._attribute_poll_thread = None

    def _attribute_poll_loop(self):
        """Poll loop for enabled polling devices."""
        import time as time_module
        poll_count = 0
        query_index = 0  # Track which query to execute next

        while self._attribute_poll_run:
            if self._controller.connected:
                try:
                    # Log every 10 polls
                    if poll_count % 10 == 0:
                        self._logger.debug(
                            "polling status: interval=%ds count=%d",
                            self._polling_interval,
                            poll_count
                        )

                    # Execute queries from polling_query in sequence
                    if self._polling_query:
                        # Get current query configuration
                        query_config = self._polling_query[query_index % len(self._polling_query)]

                        # Build query parameters based on config
                        query_params = {}
                        if isinstance(query_config, dict):
                            if len(query_config) == 0:
                                # Empty dict means full status query
                                query_params = {}
                            elif len(query_config) == 1:
                                # Single key means query_type (may contain comma-separated values)
                                key = list(query_config.keys())[0]
                                # Remove spaces around commas for compatibility: "light, sound" → "light,sound"
                                key = ",".join([k.strip() for k in key.split(",")]) if "," in key else key
                                query_params = {"query_type": key}
                        elif isinstance(query_config, set) and len(query_config) == 1:
                            # Set with single element means query_type (may contain comma-separated values)
                            key = list(query_config)[0]
                            # Remove spaces around commas for compatibility
                            key = ",".join([k.strip() for k in key.split(",")]) if "," in key else key
                            query_params = {"query_type": key}

                        # Execute the query
                        self.refresh_status(query_params)

                        # Move to next query in sequence
                        query_index += 1

                        # Wait 0.5 seconds between queries within the same cycle
                        if query_index % len(self._polling_query) != 0:
                            time.sleep(0.5)
                        else:
                            # After completing a full cycle, wait for the remaining interval
                            cycle_time = len(self._polling_query) * 0.5
                            remaining_time = max(0, self._polling_interval - cycle_time)
                            if remaining_time > 0:
                                time.sleep(remaining_time)
                    else:
                        # Fallback to full status query if no polling_query defined
                        self.refresh_status()
                        time.sleep(self._polling_interval)

                    poll_count += 1

                except Exception as e:
                    self._logger.debug("attribute poll error: %s", e)
                    time.sleep(5.0)
            else:
                time.sleep(1.0)

    def register_update(self, callback):
        self._callbacks.append(callback)

    def _on_device_update(self, status: dict, poll_location: Optional[int] = None):
        """Handle updates from the controller."""
        notify = False
        if "available" in status:
            if status["available"]:
                # Cancel any pending unavailable timer
                if self._unavailable_timer is not None:
                    self._unavailable_timer.cancel()
                    self._unavailable_timer = None
                if not self._available:
                    self._available = True
                    notify = True
                if self._pending_unavailable:
                    self._pending_unavailable = False
                    notify = True
                self._last_available_time = time.time()
            else:
                if not self._pending_unavailable:
                    self._pending_unavailable = True
                    self._last_available_time = time.time()
                    # Schedule a timer to mark unavailable after the delay
                    if self._unavailable_timer is not None:
                        self._unavailable_timer.cancel()
                    self._unavailable_timer = threading.Timer(
                        self._unavailable_delay, self._mark_unavailable
                    )
                    self._unavailable_timer.daemon = True
                    self._unavailable_timer.start()
            if notify:
                self._notify_update()
            return

        self._last_available_time = time.time()
        if self._pending_unavailable:
            self._pending_unavailable = False
            # Cancel any pending unavailable timer since we received data
            if self._unavailable_timer is not None:
                self._unavailable_timer.cancel()
                self._unavailable_timer = None
            self._available = True

        if self._device_type == 0xD9:
            # D9 push devices rely on push updates and fall through below.
            if self._d9_polling_device:
                # D9 polling devices use the dedicated poll thread.
                data_type = status.get('data_type')
                if poll_location is None and not self._d9_push_driven:
                    # 04db push: sync db_power to state and toggle alternate
                    # polling. Only db_power is consumed; other shared fields
                    # are ignored because 04db payloads may carry polluted
                    # loc=2 values copied from loc=1.
                    if data_type == '04db':
                        power = status.get('db_power')
                        if power is not None and self._data.get('db_power') != power:
                            new_data = {**self._data, 'db_power': power}
                            if power in ('off', 0):
                                # Polling stops while the drum is powered off,
                                # so the reset in apply_special_handling_for_poll
                                # never runs; reset stale status fields here.
                                self._logic_handler.reset_d9_status_for_power_off(new_data)
                            self._data = new_data
                            self._notify_update()
                        self._update_d9_alternate_polling(status)
                    return

                # Push-driven models also accept 04db pushes; poll-only
                # models only accept 03db poll responses.
                if data_type not in ('03db', '04db'):
                    return
                if data_type == '04db' and not self._d9_push_driven:
                    return

                db_location = status.get("db_location")
                drum_names = [
                    name for name, loc in self._d9_drum_locations.items()
                    if loc == db_location
                ]
                # Poll responses must match the queried drum; 04db pushes
                # and push-driven 03db responses are matched by their own
                # db_location (a slow response may arrive after the next
                # query overwrote the pending location).
                if not drum_names:
                    return
                if (
                    data_type == '03db'
                    and not self._d9_push_driven
                    and db_location != poll_location
                ):
                    return

                db_position = status.get('db_position')
                suffix = _D9_DRUM_SUFFIXES[drum_names[0]]
                poll_keys = (
                    "db_detergent_needed", "db_remain_time", "db_progress",
                    "db_running_status", "db_error_code", "db_program"
                )

                new_data = self._data.copy()
                updated_keys = []

                if db_position == 1:
                    for key, value in status.items():
                        if key not in _SKIP_KEYS:
                            new_data[key] = value
                            updated_keys.append(key)
                    # Keep db_location as the raw value reported by the device
                    # (1/2 or 3/4): entity option mappings are written with
                    # the raw ids declared in drum_locations.

                for key in poll_keys:
                    if key in status:
                        new_data[key + suffix] = status[key]
                        updated_keys.append(key + suffix)

                if self._logic_handler.apply_special_handling_for_poll(new_data, suffix, status):
                    self._data = new_data
                    self._update_d9_alternate_polling(new_data)
                    if updated_keys:
                        self._notify_update()
                return

        # Merge with existing data
        new_data = self._data.copy()
        new_data.update(status)

        # Apply logic handler special handling
        self._logic_handler.apply_special_handling(
            new_data,
            self._recent_controls,
            self._control_timeout,
            status=status
        )

        # Clean up expired recent controls
        now = time.time()
        self._recent_controls = {
            k: v for k, v in self._recent_controls.items()
            if now - v[1] < self._control_timeout
        }

        for key, (value, timestamp) in self._recent_controls.items():
            if now - timestamp < self._control_hold and new_data.get(key) != value:
                new_data[key] = value

        # Apply default values
        for key, value in self._default_values.items():
            if key not in new_data:
                new_data[key] = value

        # Apply calculations
        new_data = self._expression_evaluator.apply_calculations(new_data)

        self._data = new_data
        self._available = True
        self._notify_update()

    def _notify_update(self):
        for callback in self._callbacks:
            try:
                callback()
            except RuntimeError as e:
                # Event loop being closed during HA shutdown is expected;
                # do not spam the logs as errors for this specific case.
                if "Event loop is closed" in str(e):
                    _LOGGER.debug("[device] callback skipped (loop closed): %s", self._device_id)
                else:
                    _LOGGER.error("[device] callback failed: %s", e)
            except Exception as e:
                self._logger.error("callback failed: %s", e)

    def _update_d9_alternate_polling(self, status: dict) -> None:
        """Toggle alternate drum polling based on db_power.

        Driven by 04db push updates (and synced from 03db poll responses).
        Only the power field is consumed from 04db; other fields are ignored
        because 04db payloads may carry polluted shared fields. Only poll-only
        models reach this path: push-driven models never poll at runtime.
        """
        power = status.get('db_power')
        if power is None:
            return
        new_state = power in ('on', 1, True)
        if new_state != self._d9_alternate_polling:
            self._d9_alternate_polling = new_state
            self._logger.debug(
                "d9 alternate polling %s: db_power=%s",
                'enabled' if new_state else 'disabled', power,
            )

    def set_attribute(self, attr: str, value: Any):
        """Set a device attribute."""
        self._logger.debug("set attribute: %s=%s", attr, value)

        control = {attr: value}

        # Handle centralized control
        if self._centralized:
            now = time.time()
            for key in self._centralized:
                if key == attr:
                    continue
                recent = self._recent_controls.get(key)
                if recent and now - recent[1] < self._control_timeout:
                    control[key] = recent[0]
                elif key in self._data:
                    control[key] = self._data[key]

        # Handle special logic preparation
        control = self._logic_handler.prepare_control_data(control, self._data)
        control = self._expression_evaluator.apply_set_calculations(control)

        # Update local state optimistically
        now = time.time()
        for k, v in control.items():
            self._recent_controls[k] = (v, now)

        # Send control
        self._controller.send_control(control, current_status=self._data)

        # Trigger update to reflect optimistic state
        self._on_device_update(control)

    def set_attributes(self, controls: dict):
        """Set multiple device attributes as a single command."""
        self._logger.debug("set attributes: %s", controls)

        control = controls.copy()

        # Handle special logic preparation
        control = self._logic_handler.prepare_control_data(
            control,
            self._data,
            recent_controls=self._recent_controls,
            control_timeout=self._control_timeout,
            centralized=self._centralized
        )
        control = self._expression_evaluator.apply_set_calculations(control)

        # Update local state optimistically
        now = time.time()
        for k, v in control.items():
            self._recent_controls[k] = (v, now)

        # Send control
        self._controller.send_control(control, current_status=self._data)

        # Trigger update to reflect optimistic state
        self._on_device_update(control)

    def refresh_status(self, query: Optional[dict] = None):
        self._controller.refresh_status(query)
