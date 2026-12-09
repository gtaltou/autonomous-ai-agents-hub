from pathlib import Path

from app.tools.tool_registry import ToolRegistry


def test_registry_list_directory(
    tmp_path: Path,
) -> None:
    (tmp_path / "file.txt").touch()

    result = ToolRegistry.list_directory(
        str(tmp_path),
    )

    assert len(result) == 1


def test_registry_read_file(
    tmp_path: Path,
) -> None:
    file_path = tmp_path / "sample.txt"

    file_path.write_text(
        "developer assistant",
        encoding="utf-8",
    )

    result = ToolRegistry.read_file(
        str(file_path),
    )

    assert result == "developer assistant"


def test_registry_find_files(
    tmp_path: Path,
) -> None:
    (tmp_path / "a.py").touch()
    (tmp_path / "b.py").touch()
    (tmp_path / "c.txt").touch()

    result = ToolRegistry.find_files(
        str(tmp_path),
        "*.py",
    )

    assert len(result) == 2


def test_registry_returns_empty_list_for_unknown_path() -> None:
    result = ToolRegistry.find_files(
        "unknown",
        "*.py",
    )

    assert result == []


def test_registry_list_directory_unknown_path() -> None:
    result = ToolRegistry.list_directory(
        "unknown",
    )

    assert result == []