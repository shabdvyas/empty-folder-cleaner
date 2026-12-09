# Empty Folder Cleaner

![Python](https://img.shields.io/badge/Python-3.8%2B-blue) ![License](https://img.shields.io/badge/License-MIT-green) ![CLI](https://img.shields.io/badge/Type-CLI-orange)

A simple command-line tool that finds empty folders inside a directory tree and removes them safely. It runs as a dry run by default, so nothing is deleted until you pass `--delete`.

## Features

- Recursively scans a directory for empty folders (deepest first)
- Dry-run mode by default — lists folders without deleting anything
- `--delete` flag to actually remove the empty folders
- `--hidden` flag to include hidden folders in the scan
- Safe: only removes folders that are truly empty

## How to Run

```bash
python3 empty_folder_cleaner.py /path/to/folder
python3 empty_folder_cleaner.py /path/to/folder --delete
python3 empty_folder_cleaner.py /path/to/folder --delete --hidden
```

## Example Output

```
Found 2 empty folder(s):
  /home/user/projects/old/empty1
  /home/user/projects/old/empty2
Dry run - nothing deleted. Use --delete to remove them.
```

## Author

**Shabd Vyas** — [github.com/shabdvyas](https://github.com/shabdvyas)
