"""Translate a generated changelog into Chinese and append it below the English
content. Used by the release workflows after the changelog is built.

The English section is never modified. A Chinese section is appended after a
horizontal rule. Translation tries several free providers in order and retries
each a few times; if every provider fails (for example when the runner has no
outbound network), the file is left untouched so a release can still be
published in English.

Usage:
    python scripts/translate_changelog.py <changelog-file>
"""

from __future__ import annotations

import re
import sys
import time

import requests

TARGET = "zh-CN"
RETRIES = 3


def _google(text: str) -> str:
    resp = requests.get(
        "https://translate.googleapis.com/translate_a/single",
        params={"client": "gtx", "sl": "en", "tl": TARGET, "dt": "t", "q": text},
        headers={"User-Agent": "Mozilla/5.0"},
        timeout=15,
    )
    resp.raise_for_status()
    data = resp.json()
    return "".join(seg[0] for seg in data[0] if seg and seg[0])


def _mymemory(text: str) -> str:
    resp = requests.get(
        "https://api.mymemory.translated.net/get",
        params={"q": text, "langpair": f"en|{TARGET}"},
        timeout=15,
    )
    resp.raise_for_status()
    return resp.json()["responseData"]["translatedText"]


PROVIDERS = (("google", _google), ("mymemory", _mymemory))


def translate_line(text: str) -> str | None:
    """Return the Chinese translation of one line, or None if all providers fail."""
    for name, func in PROVIDERS:
        for attempt in range(RETRIES):
            try:
                result = func(text)
                if result and result.strip():
                    return result
            except Exception as exc:
                print(f"[translate] {name} attempt {attempt + 1} failed: {exc}")
                time.sleep(1 + attempt)
    return None


_ENTRY_RE = re.compile(r"^(\s*-\s*)(\w+)(\([^)]*\))?:\s*(.+)$")
_MENTION_RE = re.compile(r"\s+(@[\w.-]+)\s*$")


def _translate_content_line(line: str) -> str | None:
    """Translate a line while keeping the commit type/scope and @author intact."""
    match = _ENTRY_RE.match(line)
    if not match:
        return translate_line(line)
    bullet, commit_type, scope, rest = match.groups()
    mention = ""
    mention_match = _MENTION_RE.search(rest)
    if mention_match:
        mention = " " + mention_match.group(1)
        rest = rest[: mention_match.start()]
    translated = translate_line(rest)
    if translated is None:
        return None
    return f"{bullet}{commit_type}{scope or ''}: {translated}{mention}"


def _is_translatable(line: str) -> bool:
    # Keep blank lines, links and bare URLs untouched.
    return bool(line.strip()) and "http" not in line and "](" not in line


def main(path: str) -> int:
    with open(path, encoding="utf-8") as handle:
        english = handle.read()

    translated: list[str] = []
    attempts = 0
    failures = 0
    for line in english.splitlines():
        if not _is_translatable(line):
            translated.append(line)
            continue
        attempts += 1
        result = _translate_content_line(line)
        if result is None:
            failures += 1
            translated.append(line)
        else:
            translated.append(result)

    if attempts and failures == attempts:
        print("[translate] every provider failed, keeping English only")
        return 1

    with open(path, "a", encoding="utf-8") as handle:
        handle.write("\n\n---\n\n<details>\n<summary>中文翻译：</summary>\n\n")
        handle.write("\n".join(translated))
        handle.write("\n\n</details>\n")
    print(f"[translate] appended Chinese ({attempts - failures}/{attempts} lines)")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1]))
