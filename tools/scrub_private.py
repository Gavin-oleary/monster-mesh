"""Replace home-network IPs in the snapshot with placeholders (public repo).

Usage: python tools/scrub_private.py [root]   (default: repo root)
Run by sync_snapshot.ps1 after every sync; also used to rewrite history.
"""
import hashlib
import re
import sys
from pathlib import Path

# Known hosts by sha256 prefix, so the real addresses never appear in this file.
NAMED = {"211f64ec463ed8e5": "<NAS_IP>", "44c82db87ffc1e0e": "<SPARK_IP>"}
PRIVATE = re.compile(r"(?<![\d.])(?:10\.\d{1,3}|192\.168|172\.(?:1[6-9]|2\d|3[01]))\.\d{1,3}\.\d{1,3}(?![\d.])")
EXTS = {".py", ".ps1", ".cmd", ".bat", ".sh", ".md", ".json", ".jsonl", ".txt", ".csv",
        ".yaml", ".yml", ".toml", ".ini", ".cfg"}


def scrub(text: str) -> str:
    return PRIVATE.sub(lambda m: NAMED.get(hashlib.sha256(m.group(0).encode()).hexdigest()[:16], "<LAN_IP>"), text)


def main() -> None:
    root = Path(sys.argv[1] if len(sys.argv) > 1 else Path(__file__).resolve().parent.parent)
    changed = 0
    for p in root.rglob("*"):
        if p.suffix.lower() not in EXTS or ".git" in p.parts or not p.is_file():
            continue
        try:
            raw = p.read_bytes().decode("utf-8")
        except UnicodeDecodeError:
            continue
        new = scrub(raw)
        if new != raw:
            p.write_bytes(new.encode("utf-8"))
            changed += 1
    print(f"scrubbed {changed} file(s)")


if __name__ == "__main__":
    main()
