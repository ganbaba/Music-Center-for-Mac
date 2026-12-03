#!/usr/bin/env python3
"""Read-only checks for the restore recapture originals and gallery."""
from pathlib import Path
import hashlib
import json
import re
import subprocess

root = Path(__file__).resolve().parent
records = json.loads((root / "capture-index.json").read_text())
assert len(records) == 13
files = {row["file"] for row in records}
assert len(files) == len(records)
assert {
    "capture/05-runtime-write-failed.jpg",
    "capture/10-restore-progress.jpg",
    "capture/11-restore-completed.jpg",
} <= files
for row in records:
    path = root / row["file"]
    payload = path.read_bytes()
    assert payload[:2] == bytes((255, 216)), path
    assert len(payload) == row["bytes"], path
    assert hashlib.sha256(payload).hexdigest() == row["sha256"], path
    metadata = subprocess.check_output(
        ["sips", "-g", "format", "-g", "pixelWidth", "-g", "pixelHeight", str(path)],
        text=True,
    )
    assert "format: jpeg" in metadata, path
    assert "pixelWidth: 2732" in metadata and "pixelHeight: 1536" in metadata, path
    assert (row["width"], row["height"]) == (2732, 1536), path
assert {str(p.relative_to(root)) for p in (root / "capture").glob("*.jpg")} == files
expected = "".join(f"{row['sha256']}  {row['file']}\n" for row in records)
assert (root / "CHECKSUMS.sha256").read_text() == expected
for link in re.findall(r'(?:href|src)="([^"#]+)"', (root / "index.html").read_text()):
    assert (root / link).is_file(), link
print("PASS: 13 raw JPEGs; 2732x1536, bytes, SHA256, 3 required states and gallery links verified")
