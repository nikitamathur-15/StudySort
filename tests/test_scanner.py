from campusflow.scanner import scan_folder


def test_scan_folder_returns_files_and_categories(tmp_path):
    (tmp_path / "notes.pdf").touch()
    (tmp_path / "draft.txt").touch()
    (tmp_path / "subfolder").mkdir()

    results = scan_folder(tmp_path)

    assert {(path.name, category) for path, category in results} == {
        ("notes.pdf", "PDFs"),
        ("draft.txt", "Documents"),
    }