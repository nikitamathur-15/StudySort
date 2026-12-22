import tkinter as tk
from pathlib import Path
from tkinter import filedialog, messagebox

from campusflow.organizer import organize_folder
from campusflow.scanner import scan_folder
from campusflow.undo import undo_last_run


def choose_folder():
    folder = filedialog.askdirectory(title="Choose a folder to organize")
    if folder:
        selected_folder.set(folder)
        show_preview()


def write_output(message):
    preview_box.config(state="normal")
    preview_box.insert(tk.END, message + "\n")
    preview_box.see(tk.END)
    preview_box.config(state="disabled")


def clear_output():
    preview_box.config(state="normal")
    preview_box.delete("1.0", tk.END)
    preview_box.config(state="disabled")


def get_selected_folder():
    folder_text = selected_folder.get()
    if folder_text == "No folder selected":
        messagebox.showinfo("Choose a folder", "Select a folder first.")
        return None
    return Path(folder_text)


def show_preview():
    folder = get_selected_folder()
    if folder is None:
        return

    try:
        files = scan_folder(folder)
    except OSError as error:
        messagebox.showerror("Could not scan folder", str(error))
        return

    clear_output()
    if not files:
        write_output("No files found in this folder.")
        return

    write_output(f"Preview for: {folder}")
    for file_path, category in files:
        destination = folder / category / file_path.name
        if destination.exists():
            write_output(f"{file_path.name} -> skipped; destination already exists")
        else:
            write_output(f"{file_path.name} -> {destination}")


def ask_to_confirm(prompt):
    return messagebox.askyesno(
        "Confirm file changes",
        f"{prompt}\n\nStudySort will move files in the selected folder.",
    )


def organize_selected_folder():
    folder = get_selected_folder()
    if folder is None:
        return
    clear_output()
    organize_folder(folder, confirm=ask_to_confirm, report=write_output)


def undo_selected_folder():
    folder = get_selected_folder()
    if folder is None:
        return
    clear_output()
    undo_last_run(folder, confirm=ask_to_confirm, report=write_output)


root = tk.Tk()
root.title("StudySort")
root.geometry("800x520")

selected_folder = tk.StringVar(value="No folder selected")

tk.Label(root, text="Choose a folder to organize:").pack(pady=(16, 8))
tk.Label(root, textvariable=selected_folder, wraplength=760).pack(pady=5)

button_row = tk.Frame(root)
button_row.pack(pady=8)
tk.Button(button_row, text="Choose Folder", command=choose_folder).pack(side=tk.LEFT, padx=5)
tk.Button(button_row, text="Preview", command=show_preview).pack(side=tk.LEFT, padx=5)
tk.Button(button_row, text="Organize", command=organize_selected_folder).pack(side=tk.LEFT, padx=5)
tk.Button(button_row, text="Undo Moves", command=undo_selected_folder).pack(side=tk.LEFT, padx=5)

preview_box = tk.Text(root, height=20, width=100, state="disabled", wrap="word")
preview_box.pack(padx=12, pady=12, fill="both", expand=True)

root.mainloop()
