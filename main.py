#!/usr/bin/env python3
"""Entrypoint for news-image-20261205: verify entry.png and copy to output."""

from __future__ import annotations

import hashlib
import os
from pathlib import Path
import shutil
import sys

EXPECTED_SHA256 = "63f1fcea709385a1061d829dcda634f2485d56b6e85a632c705f01b9bb897562"


def sha256_file(path: Path) -> str:
    """Compute the lowercase hex SHA-256 digest of a file."""
    digest = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(65536), b""):
            digest.update(chunk)
    return digest.hexdigest()


def main() -> int:
    """Verify entry.png integrity and copy it into the configured output dir."""
    src = Path(__file__).resolve().parent / "entry.png"
    if not src.is_file():
        print(f"error: missing {src}", file=sys.stderr)
        return 1

    actual = sha256_file(src)
    if actual != EXPECTED_SHA256:
        print(
            f"error: sha256 mismatch for {src}: expected {EXPECTED_SHA256}, got {actual}",
            file=sys.stderr,
        )
        return 1

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    dst = out_dir / "entry.png"
    shutil.copy2(src, dst)
    print(f"verified {src} ({actual}) -> {dst}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
