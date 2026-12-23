# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (C) 2026 D-Modem Authors
"""Check the SHA256SUMS file of each modem folder.

Give folder paths as arguments to check only those folders. With no
argument, the script checks every folder that has a SHA256SUMS file.
"""
import hashlib
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TRACKED = ("rom", "packages", "extracted", "docs", "photos")


def sha256(path):
    """Return the SHA-256 hex digest of a file, read in 1 MiB blocks."""
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def check(folder):
    """Return a list of errors for one modem folder."""
    sums = folder / "SHA256SUMS"
    if not sums.is_file():
        return [f"{folder}: SHA256SUMS is missing"]
    errors, listed = [], set()
    for n, line in enumerate(sums.read_text().splitlines(), 1):
        digest, _, name = line.partition("  ")
        if len(digest) != 64 or not name:
            errors.append(f"{sums}:{n}: line is not in sha256sum format")
            continue
        listed.add(name)
        path = folder / name
        if not path.is_file():
            errors.append(f"{folder}/{name}: file is missing")
        elif sha256(path) != digest:
            errors.append(f"{folder}/{name}: SHA-256 is not correct")
    for sub in TRACKED:
        for p in (folder / sub).rglob("*") if (folder / sub).is_dir() else []:
            if p.is_file() and p.relative_to(folder).as_posix() not in listed:
                errors.append(f"{p.relative_to(ROOT)}: file is not in SHA256SUMS")
    if not (folder / "README.md").is_file():
        errors.append(f"{folder}: README.md is missing")
    return errors


def folders(args):
    """Return the modem folders to check: the arguments, or all folders."""
    if args:
        return [ROOT / a for a in args if (ROOT / a).is_dir()]
    return sorted(p.parent for p in ROOT.glob("*/*/SHA256SUMS"))


def main():
    """Check the folders and exit with status 1 if a check fails."""
    errors, todo = [], folders(sys.argv[1:])
    for folder in todo:
        errors += check(folder)
    for e in errors:
        print(e)
    print(f"{len(todo)} folders, {len(errors)} errors")
    sys.exit(1 if errors else 0)


if __name__ == "__main__":
    main()
