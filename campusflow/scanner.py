from pathlib import Path
from campusflow.categorizer import categorize_file


def scan_folder(folder_path):
    """Return each file and its category."""
    folder = Path(folder_path)
    if not folder.exists():
        raise FileNotFoundError(f"Folder does not exist: {folder}")
    if not folder.is_dir():
        raise NotADirectoryError(f"Not a folder: {folder}")
    return [
        (path, categorize_file(path))
        for path in folder.iterdir()
        if path.is_file()
        and path.name != "campusflow_log.json"
    ]


if __name__ == "__main__":
    test_folder = Path(
        r"C:\Users\Nikita Mathur\OneDrive\Desktop\Campus flow\test_files"
    )

    try:
        results = scan_folder(test_folder)
    except (FileNotFoundError, NotADirectoryError) as error:
        print(f"Could not scan folder: {error}")
    else:
        if not results:
            print("No files found.")
        for file_path, category in results:
            destination = test_folder / category / file_path.name
            print(f"{file_path.name} -> {destination}")