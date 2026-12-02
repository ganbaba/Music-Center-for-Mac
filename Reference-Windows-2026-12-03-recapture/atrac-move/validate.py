#!/usr/bin/env python3
"""Read-only validation of raw reference images, dimensions and gallery links."""
from pathlib import Path
import hashlib
import json
import re
import subprocess

root = Path(__file__).resolve().parent
formal = json.loads((root / "capture-index.json").read_text())["captures"]
attempts = json.loads((root / "attempts-index.json").read_text())
assert len(formal) == 16 and len(attempts) == 1
for record in formal + attempts:
    image = root / record["file"]
    payload = image.read_bytes()
    assert payload[:2] == bytes((255, 216)), image
    assert len(payload) == record["bytes"], image
    assert hashlib.sha256(payload).hexdigest() == record["sha256"], image
    metadata = subprocess.check_output(
        ["sips", "-g", "format", "-g", "pixelWidth", "-g", "pixelHeight", str(image)], text=True
    )
    assert "format: jpeg" in metadata, image
    assert "pixelWidth: 2732" in metadata and "pixelHeight: 1536" in metadata, image
    assert (record["width"], record["height"]) == (2732, 1536), image
for link in re.findall(r'(?:href|src)="([^"#]+)"', (root / "index.html").read_text()):
    assert (root / link).is_file(), link
assert len(list((root / "capture").glob("*.jpg"))) == len(formal)
print("PASS: 16 formal JPEGs + 1 separately indexed failed-input record; 2732x1536, byte counts, SHA256 and gallery links verified")
