"""Sort the files in a folder into subfolders by file type."""

import argparse
import shutil
from pathlib import Path

CATEGORIES = {
    "Images": {".png", ".jpg", ".jpeg", ".gif", ".bmp", ".webp", ".svg"},
    "Documents": {".pdf", ".doc", ".docx", ".txt", ".md", ".pptx", ".xlsx", ".csv"},
    "Audio": {".mp3", ".wav", ".flac", ".m4a"},
    "Video": {".mp4", ".mov", ".mkv", ".avi"},
    "Archives": {".zip", ".rar", ".7z", ".tar", ".gz"},
}
OTHER = "Other"


def category_for(path):
    suffix = path.suffix.lower()
    for name, suffixes in CATEGORIES.items():
        if suffix in suffixes:
            return name
    return OTHER


def find_files(folder, recursive):
    """List files to move, skipping hidden items, links and sorted folders."""
    skip = set(CATEGORIES) | {OTHER}
    for item in sorted(folder.iterdir()):
        if item.name.startswith(".") or item.is_symlink():
            continue
        if item.is_file():
            yield item
        elif recursive and item.name not in skip:
            yield from find_files(item, recursive)


def free_name(target, taken):
    """Return a path that will not overwrite another file."""
    candidate, number = target, 1
    while candidate.exists() or candidate in taken:
        candidate = target.with_name(f"{target.stem} ({number}){target.suffix}")
        number += 1
    return candidate


def plan_moves(folder, recursive=False):
    folder = Path(folder)
    moves, taken = [], set()
    for source in find_files(folder, recursive):
        target = free_name(folder / category_for(source) / source.name, taken)
        taken.add(target)
        moves.append((source, target))
    return moves


def organize(folder, dry_run=False, recursive=False):
    moves = plan_moves(folder, recursive)
    if not dry_run:
        for source, target in moves:
            target.parent.mkdir(exist_ok=True)
            shutil.move(source, target)
    return moves


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", help="folder to organize")
    parser.add_argument("--dry-run", action="store_true", help="preview without moving")
    parser.add_argument("--recursive", action="store_true", help="include subfolders")
    args = parser.parse_args()

    folder = Path(args.folder)
    if not folder.is_dir():
        parser.error(f"not a folder: {folder}")

    moves = organize(folder, args.dry_run, args.recursive)
    for source, target in moves:
        print(f"{source.relative_to(folder)} -> {target.relative_to(folder)}")
    word = "would be moved" if args.dry_run else "moved"
    print(f"{len(moves)} file(s) {word}")


if __name__ == "__main__":
    main()
