# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (C) 2026 D-Modem Authors
"""Write README.md and SHA256SUMS in each modem folder from tools/models.py."""
import hashlib
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from models import MODELS, SECTIONS  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent


def sha256(path):
    """Return the SHA-256 hex digest of a file, read in 1 MiB blocks."""
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def content_files(folder):
    """Return every file in the tracked subfolders of one modem folder, sorted."""
    return sorted(p for sub in SECTIONS if (folder / sub).is_dir()
                  for p in (folder / sub).rglob("*") if p.is_file())


def write_sums(folder):
    """Write SHA256SUMS for every tracked file of one folder."""
    (folder / "SHA256SUMS").write_text(
        "".join(f"{sha256(p)}  {p.relative_to(folder).as_posix()}\n" for p in content_files(folder)))


def file_rows(folder, described):
    """Return the Markdown table rows for the files of one folder."""
    rows = []
    for p in content_files(folder):
        rel = p.relative_to(folder).as_posix()
        if rel.startswith("photos/"):
            continue
        rows.append(f"| `{rel}` | {p.stat().st_size} | {described.get(p.name, '')} |")
    return rows


def write_readme(rel, meta):
    """Write README.md for one modem folder."""
    folder = ROOT / rel
    described = meta.get("files", {})
    for name in described:
        if not any(p.name == name for p in content_files(folder)):
            raise SystemExit(f"{rel}: {name} is missing")
    out = [f"# {meta['title']}", "", meta["source"], ""]
    if meta.get("hardware"):
        out += ["## Hardware", ""] + [f"- {line}" for line in meta["hardware"]] + [""]
    out += ["## Files", ""]
    present = [s for s in SECTIONS if s != "photos" and (folder / s).is_dir()]
    out += [f"- `{s}/`: {SECTIONS[s]}" for s in present] + [""]
    out += ["| File | Size | Content |", "|---|---|---|"] + file_rows(folder, described)
    out += ["", "The SHA-256 of each file is in [SHA256SUMS](SHA256SUMS)."]
    if (folder / "photos").is_dir():
        out += ["", "## Photos", "", "The [photos/](photos/) folder has photos of the modem and its board."]
    if meta.get("notes"):
        out += ["", "## Notes", ""] + [f"- {n}" for n in meta["notes"]]
    out += ["", "## Rights", "", "Refer to [NOTICE.md](../../NOTICE.md).", ""]
    (folder / "README.md").write_text("\n".join(out))


def write_index():
    """Replace the table between the index markers in the top README.md."""
    top = ROOT / "README.md"
    text = top.read_text()
    start, end = "<!-- index:start -->", "<!-- index:end -->"
    head, rest = text.split(start, 1)
    tail = rest.split(end, 1)[1]
    rows = ["| Folder | Firmware | Source |", "|---|---|---|"]
    for rel, meta in sorted(MODELS.items()):
        own = "chip read by us" if "Sydney read" in meta["source"] or "Sydney removed" in meta["source"] \
            or "Sydney supplied" in meta["source"] or "read by us" in meta["source"] else "public"
        if "not recorded" in meta["source"]:
            own = "not recorded"
        rows.append(f"| [{rel}]({rel}/) | {meta['title']} | {own} |")
    top.write_text(head + start + "\n" + "\n".join(rows) + "\n" + end + tail)


def main():
    """Write the files for each folder in MODELS, then the index."""
    for rel, meta in MODELS.items():
        write_readme(rel, meta)
        write_sums(ROOT / rel)
    write_index()
    print(f"{len(MODELS)} folders")


if __name__ == "__main__":
    main()
