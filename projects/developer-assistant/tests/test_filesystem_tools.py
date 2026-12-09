from pathlib import Path

import pytest

from app.tools.filesystem_tools import (
    list_directory,
    read_file,
)


def test_list_directory_returns_list(tmp_path: Path) -> None:
    (tmp_path / "file1.txt").touch()
    (tmp_path / "file2.txt").touch()

    result = list_directory(str(tmp_path))

    assert isinstance(result, list)
    assert len(result) == 2


def test_list_directory_empty_directory(
    tmp_path: Path,
) -> None:
    result = list_directory(str(tmp_path))

    assert result == []


def test_list_directory_non_existing_path() -> None:
    result = list_directory("does-not-exist")

    assert result == []


def test_read_file_returns_content(
    tmp_path: Path,
) -> None:
    file_path = tmp_path / "sample.txt"

    file_path.write_text(
        "hello developer assistant",
        encoding="utf-8",
    )

    result = read_file(str(file_path))

    assert result == "hello developer assistant"


def test_read_file_missing_file() -> None:
    with pytest.raises(FileNotFoundError):
        read_file("missing.txt")