# File Organizer CLI

Sorts the files in a folder into Images, Documents, Audio, Video, Archives and Other.

## Usage

    python organizer.py "path\to\folder" --dry-run

- `--dry-run` previews the moves without changing anything.
- `--recursive` also pulls files out of subfolders.

Always preview first, and do not run it on a code project or a system folder.
Files are renamed rather than overwritten. There is no undo.

## Tests

    pip install pytest
    python -m pytest
