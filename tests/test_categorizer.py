from pathlib import Path

import pytest

from campusflow.categorizer import categorize_file


@pytest.mark.parametrize(
    ("filename", "expected"),
    [
        ("notes.pdf", "PDFs"),
        ("essay.docx", "Documents"),
        ("photo.JPG", "Images"),
        ("lecture.mp4", "Videos"),
        ("recording.mp3", "Audio"),
        ("archive.zip", "Others"),
    ],
)
def test_categorize_file(filename, expected):
    assert categorize_file(Path(filename)) == expected