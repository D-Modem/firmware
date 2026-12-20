# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (C) 2026 D-Modem Authors
"""Write README.md and SHA256SUMS in each modem folder from tools/models.py."""
import hashlib
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from models import MODELS  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent


def sha256(path):
    """Return the SHA-256 hex digest of a file."""
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def write_sums(folder):
    """Write SHA256SUMS for every file in rom/ and photos/ of one folder."""
    files = sorted(p for sub in ("rom", "photos") if (folder / sub).is_dir()
                   for p in (folder / sub).iterdir() if p.is_file())
    (folder / "SHA256SUMS").write_text(
        "".join(f"{sha256(p)}  {p.relative_to(folder).as_posix()}\n" for p in files))


def write_readme(rel, meta):
    """Write README.md for one modem folder."""
    folder = ROOT / rel
    rom = folder / "rom"
    for name in meta["files"]:
        if not (rom / name).is_file():
            raise SystemExit(f"{rel}: rom/{name} is missing")
    out = [f"# {meta['title']}", "", meta["read"], "", "## Hardware", ""]
    out += [f"- {line}" for line in meta["hardware"]]
    out += ["", "## Files", "", "| File | Size | Content |", "|---|---|---|"]
    for name, text in meta["files"].items():
        out.append(f"| `rom/{name}` | {(rom / name).stat().st_size} | {text} |")
    out += ["", "The SHA-256 of each file is in [SHA256SUMS](SHA256SUMS)."]
    if (folder / "photos").is_dir():
        out += ["", "## Photos", "", "The [photos/](photos/) folder has photos of the modem and its board."]
    if meta.get("notes"):
        out += ["", "## Notes", ""] + [f"- {n}" for n in meta["notes"]]
    out += ["", "## Rights", "", "Refer to [NOTICE.md](../../NOTICE.md).", ""]
    (folder / "README.md").write_text("\n".join(out))


def main():
    """Write the files for each folder in MODELS."""
    for rel, meta in MODELS.items():
        write_readme(rel, meta)
        write_sums(ROOT / rel)
        print(rel)


if __name__ == "__main__":
    main()
