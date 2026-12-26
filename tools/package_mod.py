#!/usr/bin/env python3
"""Create an Android-friendly Mindustry mod ZIP with mod.hjson at its root."""
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "dist" / "Nucleardustry.zip"
INCLUDE = ("mod.hjson", "scripts", "sprites", "bundles", "README.md")


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    with ZipFile(OUTPUT, "w", compression=ZIP_DEFLATED, compresslevel=9) as archive:
        for entry in INCLUDE:
            source = ROOT / entry
            if source.is_dir():
                files = sorted(path for path in source.rglob("*") if path.is_file())
                for path in files:
                    archive.write(path, path.relative_to(ROOT).as_posix())
            elif source.is_file():
                archive.write(source, source.relative_to(ROOT).as_posix())
            else:
                raise FileNotFoundError(f"Required mod path is missing: {entry}")
    print(f"Created {OUTPUT.relative_to(ROOT)} ({OUTPUT.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
