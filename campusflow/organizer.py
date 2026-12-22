import argparse
import json
import shutil
from pathlib import Path

from campusflow.scanner import LOG_NAME, scan_folder


def _read_log(log_path):
    if not log_path.exists():
        return []
    data = json.loads(log_path.read_text(encoding="utf-8"))
    if not isinstance(data, list) or any(
        not isinstance(item, dict)
        or not isinstance(item.get("source"), str)
        or not isinstance(item.get("destination"), str)
        for item in data
    ):
        raise ValueError("Activity log has an unexpected format.")
    return data


def _write_log(log_path, entries):
    temporary_path = log_path.with_name(log_path.name + ".tmp")
    temporary_path.write_text(json.dumps(entries, indent=2), encoding="utf-8")
    temporary_path.replace(log_path)


def organize_folder(folder_path, confirm=None, report=print):
    """Preview file moves and perform them only after explicit confirmation."""
    if confirm is None:
        confirm = lambda prompt: input(prompt)
    folder = Path(folder_path).expanduser().resolve()
    try:
        files = scan_folder(folder)
    except OSError as error:
        report(f"Could not scan folder: {error}")
        return

    if not files:
        report("No files to organize.")
        return

    report(f"Preview for: {folder}")
    planned = []
    for file_path, category in files:
        destination = folder / category / file_path.name
        if destination.exists():
            report(f"{file_path.name} -> skipped; destination already exists: {destination}")
        else:
            report(f"{file_path.name} -> {destination}")
            planned.append((file_path, destination))

    if not planned:
        report("Nothing can be moved: all destination names already exist.")
        return

    answer = confirm("Move these files? Type yes to confirm:")
    approved = answer if isinstance(answer, bool) else str(answer).strip().lower() == "yes"
    if not approved:
        report("Cancelled. No files were moved.")
        return

    log_path = folder / LOG_NAME
    try:
        log = _read_log(log_path)
    except (OSError, json.JSONDecodeError, ValueError) as error:
        report(f"Could not read the activity log; no files were moved: {error}")
        return

    moved_count = 0
    for source, destination in planned:
        # Recheck immediately before moving in case the destination appeared
        # after the preview.
        if destination.exists():
            report(f"Skipped (destination appeared): {destination}")
            continue

        try:
            destination.parent.mkdir(exist_ok=True)
            shutil.move(str(source), str(destination))
        except OSError as error:
            report(f"Could not move {source.name}: {error}")
            continue

        entry = {"source": str(source), "destination": str(destination)}
        try:
            _write_log(log_path, [*log, entry])
        except OSError as error:
            # Try to put the file back if its move could not be recorded.
            try:
                shutil.move(str(destination), str(source))
                report(f"Move was not logged; restored: {source}")
            except OSError as restore_error:
                report(
                    f"Could not save the log ({error}) or restore {source} "
                    f"({restore_error}). The file is at: {destination}"
                )
            continue

        log.append(entry)
        moved_count += 1
        report(f"Moved: {source.name} -> {destination}")

    report(f"Organization complete. {moved_count} file(s) moved.")


def main():
    default_folder = Path(__file__).resolve().parent.parent / "test_files"
    parser = argparse.ArgumentParser(description="Safely organize files by type.")
    parser.add_argument(
        "folder", nargs="?", type=Path, default=default_folder,
        help="folder to organize (defaults to the project's test_files folder)",
    )
    args = parser.parse_args()
    organize_folder(args.folder)


if __name__ == "__main__":
    main()
