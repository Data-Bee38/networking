#!/usr/bin/env python3
"""Read-only inventory of files with selected extensions in a chosen directory."""
from pathlib import Path
import argparse
import csv

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", nargs="?", help="Folder to inspect; prompts if omitted")
    parser.add_argument("--extensions", default=".txt",
                        help="Comma-separated extensions, e.g. .txt,.log,.cfg")
    parser.add_argument("--output", default="file_inventory.csv")
    args = parser.parse_args()

    folder_text = args.directory or input("Directory to inspect: ").strip()
    folder = Path(folder_text).expanduser()
    if not folder.is_dir():
        parser.error(f"Not a directory: {folder}")

    extensions = {ext.strip().lower() if ext.strip().startswith(".")
                  else "." + ext.strip().lower()
                  for ext in args.extensions.split(",") if ext.strip()}
    matches = []
    for path in folder.rglob("*"):
        try:
            if path.is_file() and path.suffix.lower() in extensions:
                matches.append((str(path), path.stat().st_size))
        except OSError as exc:
            print(f"Skipping {path}: {exc}")

    print(f"Found {len(matches)} matching files.")
    for name, size in matches:
        print(f"{name} ({size} bytes)")

    output = Path(args.output)
    with output.open("w", newline="", encoding="utf-8") as csvfile:
        writer = csv.writer(csvfile)
        writer.writerow(["path", "size_bytes"])
        writer.writerows(matches)
    print(f"\nCSV report saved to: {output.resolve()}")

if __name__ == "__main__":
    main()
