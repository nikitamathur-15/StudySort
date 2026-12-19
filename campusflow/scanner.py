import argparse
from pathlib import Path

from campusflow.categorizer import categorize_file

LOG_NAME = "campusflow_log.json"


def scan_folder(folder_path):
    """Return direct child files and their categories without changing them."""
    folder = Path(folder_path).expanduser()
    if not folder.exists():
        raise FileNotFoundError(f"Folder does not exist: {folder}")
    if not folder.is_dir():
        raise NotADirectoryError(f"Not a folder: {folder}")

    return [
        (path, categorize_file(path))
        for path in sorted(folder.iterdir(), key=lambda item: item.name.lower())
        if path.is_file() and path.name not in {LOG_NAME, LOG_NAME + ".tmp"}
    ]


def main():
    default_folder = Path(__file__).resolve().parent.parent / "test_files"
    parser = argparse.ArgumentParser(description="Preview file categories.")
    parser.add_argument(
        "folder", nargs="?", type=Path, default=default_folder,
        help="folder to scan (defaults to the project's test_files folder)",
    )
    args = parser.parse_args()

    try:
        results = scan_folder(args.folder)
    except (OSError, NotADirectoryError) as error:
        print(f"Could not scan folder: {error}")
        return 1

    if not results:
        print("No files found.")
        return 0

    print(f"Preview for: {args.folder}")
    for file_path, category in results:
        print(f"{file_path.name} -> {args.folder / category / file_path.name}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
