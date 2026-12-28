"""Post-process a built snelkat documentation set for snelkat.github.io.

    python docs_overlay.py release DIR   # the docs of the latest release, at /docs/
    python docs_overlay.py dev DIR       # the docs of snelkat's main, at /docs/dev/

Both: links to the docs' old address (https://pythonic.nl/snelkat/) become
links to https://snelkat.github.io/docs/ (owner, 2026-12-21: never link
pythonic.nl), and the run fails if any remain.

release: the known-limits page and the calibration guide get a note near the
top that newer findings about the release are in the development version.

dev: every page gets a banner saying it is the development version, that
commands may differ from the released version, with a link to the release
docs.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

OLD = re.compile(r"https?://pythonic\.nl/snelkat/")
# Newer sources link to the website's release docs directly; in the dev set
# those links point at the dev copy so the set stays self-contained.
SITE_RELEASE = re.compile(r"https://snelkat\.github\.io/docs/(?!dev/)")
NEW = {"release": "https://snelkat.github.io/docs/", "dev": "https://snelkat.github.io/docs/dev/"}

STYLE = (
    "margin:0;padding:0.75rem 1rem;background:#fff3d6;color:#10131a;"
    "border-bottom:2px solid #e8a33d;font:15px/1.45 system-ui,sans-serif;"
    "text-align:center"
)

BANNER = (
    '<div class="snelkat-dev-banner" role="note" style="{style}">'
    "<strong>Development version.</strong> These pages follow snelkat's main branch, "
    "not the release that <code>pip install snelkat</code> gives you: commands and "
    "options here may differ from the released version. "
    '<a href="{release}" style="color:#a8640f">Read the docs of the latest release</a>.'
    "</div>"
)

NOTE = (
    '<div class="admonition note snelkat-dev-note" role="note">'
    '<p class="admonition-title">Newer findings</p>'
    "<p>Findings about this release made after it shipped are in the "
    '<a href="{dev}">development version of this page</a>. Its commands and options '
    "can differ from the released version.</p></div>"
)

# Pages of the release set that link to their development twin.
NOTED = ("limits.html", "howto/calibrate.html")


def rel_prefix(page: Path, root: Path) -> str:
    depth = len(page.relative_to(root).parts) - 1
    return "../" * depth


TEXT_SUFFIXES = {".html", ".js", ".txt", ".json", ".xml"}


def rewrite_links(root: Path, new: str) -> None:
    for page in root.rglob("*"):
        if not page.is_file() or page.suffix not in TEXT_SUFFIXES:
            continue
        text = page.read_text(encoding="utf-8")
        new_text = OLD.sub(new, text)
        if new.endswith("/dev/"):
            new_text = SITE_RELEASE.sub(new, new_text)
        if new_text != text:
            page.write_text(new_text, encoding="utf-8")


def check_links(root: Path) -> list[str]:
    bad = []
    for page in root.rglob("*"):
        if page.is_file() and page.suffix in TEXT_SUFFIXES:
            if "pythonic.nl/snelkat" in page.read_text(encoding="utf-8", errors="replace"):
                bad.append(str(page.relative_to(root)))
    return bad


def insert_after_body(text: str, html: str) -> str:
    m = re.search(r"<body[^>]*>", text)
    if not m:
        raise ValueError("no <body>")
    return text[: m.end()] + html + text[m.end():]


def insert_after_h1(text: str, html: str) -> str:
    m = re.search(r"</h1>", text)
    if not m:
        raise ValueError("no </h1>")
    return text[: m.end()] + html + text[m.end():]


def release(root: Path) -> None:
    for name in NOTED:
        page = root / name
        if not page.is_file():
            raise SystemExit(f"{name} is missing from the release docs")
        dev = rel_prefix(page, root) + "dev/" + name
        page.write_text(insert_after_h1(page.read_text(encoding="utf-8"), NOTE.format(dev=dev)), encoding="utf-8")


def dev(root: Path) -> None:
    for page in root.rglob("*.html"):
        # root is .../docs/dev; the release docs are one level up.
        release_home = rel_prefix(page, root) + "../index.html"
        text = page.read_text(encoding="utf-8")
        if "snelkat-dev-banner" in text or "<body" not in text:
            continue
        page.write_text(insert_after_body(text, BANNER.format(style=STYLE, release=release_home)), encoding="utf-8")


def main() -> None:
    if len(sys.argv) != 3 or sys.argv[1] not in {"release", "dev"}:
        raise SystemExit(__doc__)
    kind, root = sys.argv[1], Path(sys.argv[2])
    if not (root / "index.html").is_file():
        raise SystemExit(f"{root} has no index.html")
    rewrite_links(root, NEW[kind])
    (release if kind == "release" else dev)(root)
    bad = check_links(root)
    if bad:
        raise SystemExit("links to pythonic.nl/snelkat remain in: " + ", ".join(bad))
    print(f"{kind}: {sum(1 for _ in root.rglob('*.html'))} pages in {root}")


if __name__ == "__main__":
    main()
