def categorize_file(file_path):
    """Choose a folder category based on a file's extension."""
    extension = file_path.suffix.lower()

    if extension == ".pdf":
        return "PDFs"
    if extension in {".doc", ".docx", ".txt", ".rtf"}:
        return "Documents"
    if extension in {".jpg", ".jpeg", ".png", ".gif"}:
        return "Images"
    if extension in {".mp4", ".mov", ".mkv"}:
        return "Videos"
    if extension in {".mp3", ".wav", ".m4a"}:
        return "Audio"
    return "Others"