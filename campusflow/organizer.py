import shutil
from pathlib import Path
import json

from campusflow.scanner import scan_folder


def organize_folder(folder_path):
    folder = Path(folder_path)
    files = scan_folder(folder)

    if not files:
        print("No files to organize.")
        return

    print("Preview:")
    for file_path, category in files:
        destination = folder / category / file_path.name
        if destination.exists():
            print(f"{file_path.name} -> skipped; destination already exists: {destination}")
        else:
            print(f"{file_path.name} -> {destination}")

    answer = input("Move these files? Type yes to confirm: ").strip().lower()
    if answer != "yes":
        print("Cancelled. No files were moved.")
        return

    for file_path, category in files:
        destination_folder = folder / category
        destination_folder.mkdir(exist_ok=True)
        destination = destination_folder / file_path.name

        if destination.exists():
            print(f"Skipped (destination exists): {destination}")
            continue

        try:
            shutil.move(str(file_path), str(destination))
            log_path = folder / "campusflow_log.json"
            log = []
            if log_path.exists():
                log = json.loads(log_path.read_text(encoding="utf-8"))

            log.append({
                "source": str(file_path),
                "destination": str(destination),
            })
            log_path.write_text(json.dumps(log, indent=2), encoding="utf-8")
            print(f"Moved: {file_path.name} -> {destination}")
        except OSError as error:
            print(f"Could not move {file_path.name}: {error}")


if __name__ == "__main__":
    test_folder = Path(
        r"C:\Users\Nikita Mathur\OneDrive\Desktop\Campus flow\test_files"
    )
    organize_folder(test_folder)