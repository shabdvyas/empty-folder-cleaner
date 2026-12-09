#!/usr/bin/env python3
"""Empty Folder Cleaner - find and remove empty folders in a directory tree.

Usage:
    python3 empty_folder_cleaner.py <directory> [--delete] [--hidden]
"""
import argparse
import os
import sys


def find_empty_folders(root, include_hidden=False):
    """Return a list of empty folders under root (deepest first)."""
    empty = []
    for dirpath, dirnames, filenames in os.walk(root, topdown=False):
        if not include_hidden and os.path.basename(dirpath).startswith("."):
            continue
        if not dirnames and not filenames:
            empty.append(dirpath)
        elif not filenames:
            # Folder only contains subfolders that are all empty.
            if all(os.path.join(dirpath, d) in empty for d in dirnames):
                empty.append(dirpath)
    return empty


def main():
    parser = argparse.ArgumentParser(description="Find and remove empty folders.")
    parser.add_argument("directory", help="Directory to scan")
    parser.add_argument("--delete", action="store_true",
                        help="Actually delete the empty folders (default: dry run)")
    parser.add_argument("--hidden", action="store_true",
                        help="Also consider hidden folders")
    args = parser.parse_args()

    if not os.path.isdir(args.directory):
        print(f"Error: '{args.directory}' is not a directory.")
        return 1

    empty = find_empty_folders(os.path.abspath(args.directory), args.hidden)
    if not empty:
        print("No empty folders found.")
        return 0

    print(f"Found {len(empty)} empty folder(s):")
    for folder in empty:
        print(f"  {folder}")

    if args.delete:
        removed = 0
        for folder in empty:
            try:
                os.rmdir(folder)
                removed += 1
            except OSError as exc:
                print(f"Could not remove {folder}: {exc}")
        print(f"Removed {removed} empty folder(s).")
    else:
        print("Dry run - nothing deleted. Use --delete to remove them.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
