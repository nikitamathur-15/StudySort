# StudySort

StudySort is a Python prototype that scans a folder and sorts student files by type.

## Features

- Categorizes files as PDFs, Documents, Images, Videos, Audio, or Others
- Previews destination paths before organizing
- Requires you to type `yes` before moving files
- Skips files when a same-named destination already exists
- Records successful moves in a JSON activity log
- Offers an undo command that previews restorations and asks for confirmation
- Includes a desktop window to choose a folder, preview moves, organize, and undo

## Requirements

- Python 3
- `pytest` to run the tests

## Set up

From the project folder, create a virtual environment:

```powershell
python -m venv .venv
```

If Windows cannot find `python`, use the full path to your Python interpreter instead.

Install pytest into the virtual environment:

```powershell
.\.venv\Scripts\python.exe -m pip install pytest
```

## Run

Open the desktop app:

```powershell
.\.venv\Scripts\python.exe -m campusflow.app
```

Choose a folder, review the preview, then use **Organize**. StudySort asks you
to confirm before moving files. **Undo Moves** restores moves recorded in that
folder's activity log, with a confirmation prompt.

The command-line options are also available:

Scan the sample folder:

```powershell
.\.venv\Scripts\python.exe -m campusflow.scanner
```

Preview and organize the sample folder:

```powershell
.\.venv\Scripts\python.exe -m campusflow.organizer
```

Undo moves recorded in the activity log:

```powershell
.\.venv\Scripts\python.exe -m campusflow.undo
```

The organizer moves files only after you type `yes` at its confirmation prompt.
All three commands default to the project's `test_files` folder. To use another
folder, add its path after the module name and put quotes around paths containing
spaces. For example:

```powershell
.\.venv\Scripts\python.exe -m campusflow.organizer "C:\Users\YourName\Documents\Course Files"
```

## Run tests

```powershell
.\.venv\Scripts\python.exe -m pytest
```

## Limitations

This is an early prototype. Scanning covers files directly inside the selected
folder and does not scan subfolders. Test with copies of files before using the
organizer on important materials.
