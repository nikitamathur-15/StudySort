import argparse
import json
import shutil
from pathlib import Path

from campusflow.scanner import LOG_NAME


def _is_within(path, folder):
    try:
        path.resolve().relative_to(folder.resolve())
        return path.resolve() != folder.resolve()
    except (OSError, ValueError):
        return False


def _write_log(log_path, entries):
    temporary_path = log_path.with_name(log_path.name + ".tmp")
    temporary_path.write_text(json.dumps(entries, indent=2), encoding="utf-8")
    temporary_path.replace(log_path)


def undo_last_run(folder_path, confirm=None, report=print):
    """Restore logged moves inside the selected folder after confirmation."""
    if confirm is None:
        confirm = lambda prompt: input(prompt)
    folder = Path(folder_path).expanduser().resolve()
    log_path = folder / LOG_NAME

    if not log_path.exists():
        report("No activity log found.")
        return

    try:
        log = json.loads(log_path.read_text(encoding="utf-8"))
        if not isinstance(log, list) or any(
            not isinstance(item, dict)
            or not isinstance(item.get("source"), str)
            or not isinstance(item.get("destination"), str)
            for item in log
        ):
            raise ValueError("Activity log has an unexpected format.")
    except (OSError, json.JSONDecodeError, ValueError) as error:
        report(f"Could not read the activity log: {error}")
        return

    if not log:
        report("The activity log is empty.")
        return

    report(f"Undo preview for: {folder}")
    for item in reversed(log):
        report(f"{item['destination']} -> {item['source']}")

    answer = confirm("Undo these moves? Type yes to confirm:")
    approved = answer if isinstance(answer, bool) else str(answer).strip().lower() == "yes"
    if not approved:
        report("Cancelled. No files were moved.")
        return

    restored = 0
    for index in range(len(log) - 1, -1, -1):
        item = log[index]
        source = Path(item["source"])
        destination = Path(item["destination"])

        if not _is_within(source, folder) or not _is_within(destination, folder):
            report("Skipped a log entry whose paths are outside the selected folder.")
            continue
        if source.exists():
            report(f"Skipped (original path already exists): {source}")
            continue
        if not destination.is_file():
            report(f"Skipped (organized file is missing): {destination}")
            continue

        try:
            source.parent.mkdir(parents=True, exist_ok=True)
            shutil.move(str(destination), str(source))
        except OSError as error:
            report(f"Could not restore {source}: {error}")
            continue

        log.pop(index)
        try:
            _write_log(log_path, log)
        except OSError as error:
            report(
                f"Restored {source}, but could not update the activity log: {error}"
            )
            return

        restored += 1
        report(f"Restored: {source}")

    report(f"Undo complete. {restored} file(s) restored.")


def main():
    default_folder = Path(__file__).resolve().parent.parent / "test_files"
    parser = argparse.ArgumentParser(description="Undo logged file moves.")
    parser.add_argument(
        "folder", nargs="?", type=Path, default=default_folder,
        help="folder to restore (defaults to the project's test_files folder)",
    )
    args = parser.parse_args()
    undo_last_run(args.folder)


if __name__ == "__main__":
    main()
