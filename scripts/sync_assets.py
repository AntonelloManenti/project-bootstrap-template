#!/usr/bin/env python3
"""Cross-platform skeleton to propagate brand assets to generated targets.

Intended flow (once the project stack is selected):
- Read master assets from `assets/brand/source/`.
- Respect protected/approved assets listed in `docs/DESIGN.md`.
- Generate `.ico`, `.icns`, favicons, and packaging icons inside
  `assets/brand/generated/`.
"""

from __future__ import annotations

from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SOURCE_DIR = ROOT / "assets" / "brand" / "source"
GENERATED_DIR = ROOT / "assets" / "brand" / "generated"

MASTER_ASSETS = {
    "stable_icon": SOURCE_DIR / "app-icon-master.png",
    "beta_icon": SOURCE_DIR / "app-icon-beta-master.png",
    "site_logo": SOURCE_DIR / "site-logo.png",
    "readme_hero": SOURCE_DIR / "readme-hero.png",
}


def main() -> int:
    """Validate template directories and report available master assets."""
    GENERATED_DIR.mkdir(parents=True, exist_ok=True)
    SOURCE_DIR.mkdir(parents=True, exist_ok=True)

    print("Asset sync skeleton ready.")
    print(f"Source directory:    {SOURCE_DIR.relative_to(ROOT)}")
    print(f"Generated directory: {GENERATED_DIR.relative_to(ROOT)}")

    for name, path in MASTER_ASSETS.items():
        status = "found" if path.exists() else "missing"
        print(f"  - {name}: {path.relative_to(ROOT)} [{status}]")

    print(
        "\nNo stack-specific converters configured yet. "
        "Add .ico/.icns/favicon generation logic here once the target stack is chosen."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
