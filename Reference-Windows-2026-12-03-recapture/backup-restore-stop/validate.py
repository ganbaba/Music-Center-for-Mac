#!/usr/bin/env python3
"""Read-only checks for Windows backup/restore stop references."""
from pathlib import Path
import hashlib
import json
import re
import subprocess

root = Path(__file__).resolve().parent
records = json.loads((root / "capture-index.json").read_text())
assert len(records) == 21
files = {row["file"] for row in records}
assert len(files) == len(records)
assert {
    "capture/10-backup-stop-confirmation.jpg",
    "capture/11-backup-stopped-return-library.jpg",
    "capture/15-restore-stop-confirmation.jpg",
    "capture/16-restore-stopped-return-library.jpg",
    "capture/21-original-audio-sha256.jpg",
} <= files
for row in records:
    path = root / row["file"]
    payload = path.read_bytes()
    assert payload[:2] == bytes((255, 216)), path
    assert len(payload) == row["bytes"], path
    assert hashlib.sha256(payload).hexdigest() == row["sha256"], path
    metadata = subprocess.check_output(
        ["sips", "-g", "format", "-g", "pixelWidth", "-g", "pixelHeight", str(path)], text=True
    )
    assert "format: jpeg" in metadata, path
    assert "pixelWidth: 2732" in metadata and "pixelHeight: 1536" in metadata, path
    assert (row["width"], row["height"]) == (2732, 1536), path
assert {str(p.relative_to(root)) for p in (root / "capture").glob("*.jpg")} == files
assert (root / "CHECKSUMS.sha256").read_text() == "".join(
    f"{row['sha256']}  {row['file']}\n" for row in records
)
for link in re.findall(r'(?:href|src)="([^"#]+)"', (root / "index.html").read_text()):
    assert (root / link).is_file(), link
attempts = json.loads((root / "attempts.json").read_text())
assert len(attempts["backupAttemptsWithoutStop"]) == 3
print("PASS: 21 raw JPEGs; 2732x1536, bytes, SHA256, required stop states and gallery links verified; 3 unsuccessful stop attempts recorded")
