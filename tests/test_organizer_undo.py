import json

from campusflow.organizer import organize_folder
from campusflow.undo import undo_last_run


def test_organizer_cancel_does_not_move_files(tmp_path, monkeypatch, capsys):
    source = tmp_path / "draft.txt"
    source.write_text("practice text", encoding="utf-8")
    monkeypatch.setattr("builtins.input", lambda _prompt: "no")

    organize_folder(tmp_path)

    assert source.read_text(encoding="utf-8") == "practice text"
    assert not (tmp_path / "Documents" / "draft.txt").exists()
    assert "Cancelled" in capsys.readouterr().out


def test_organizer_skips_existing_destination(tmp_path):
    source = tmp_path / "draft.txt"
    source.write_text("source contents", encoding="utf-8")
    destination = tmp_path / "Documents" / "draft.txt"
    destination.parent.mkdir()
    destination.write_text("keep this", encoding="utf-8")

    organize_folder(tmp_path)

    assert source.read_text(encoding="utf-8") == "source contents"
    assert destination.read_text(encoding="utf-8") == "keep this"


def test_organize_then_undo_restores_file_and_clears_log(tmp_path, monkeypatch):
    source = tmp_path / "draft.txt"
    source.write_text("practice text", encoding="utf-8")
    monkeypatch.setattr("builtins.input", lambda _prompt: "yes")

    organize_folder(tmp_path)
    destination = tmp_path / "Documents" / "draft.txt"
    log_path = tmp_path / "campusflow_log.json"
    assert not source.exists()
    assert destination.read_text(encoding="utf-8") == "practice text"
    assert json.loads(log_path.read_text(encoding="utf-8"))

    undo_last_run(tmp_path)

    assert source.read_text(encoding="utf-8") == "practice text"
    assert not destination.exists()
    assert json.loads(log_path.read_text(encoding="utf-8")) == []
