import json
import shutil
from pathlib import Path

LOG_NAME = "campusflow_log.json"


def undo_last_run(folder_path):
    folder = Path(folder_path)
    log_path = folder / LOG_NAME

    if not log_path.exists():
        print("No activity log found.")
        return

    try:
        log = json.loads(log_path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as error:
        print(f"Could not read the activity log: {error}")
        return

    if not log:
        print("The activity log is empty.")
        return

    print("Undo preview:")
    for item in reversed(log):
        print(f"{item['destination']} -> {item['source']}")

    if input("Undo these moves? Type yes to confirm: ").strip().lower() != "yes":
        print("Cancelled. No files were moved.")
        return

    for item in reversed(log):
        source = Path(item["source"])
        destination = Path(item["destination"])

        if source.exists():
            print(f"Skipped (original path exists): {source}")
            continue
        if not destination.exists():
            print(f"Skipped (organized file is missing): {destination}")
            continue

        try:
            source.parent.mkdir(parents=True, exist_ok=True)
            shutil.move(str(destination), str(source))
            print(f"Restored: {source}")
        except OSError as error:
            print(f"Could not restore {source}: {error}")
        if __name__ == "__main__":
            test_folder = Path(
                r"C:\Users\Nikita Mathur\OneDrive\Desktop\Campus flow\test_files"
        )
            undo_last_run(test_folder)