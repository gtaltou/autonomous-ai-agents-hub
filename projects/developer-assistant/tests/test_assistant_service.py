from pathlib import Path

from app.services.assistant_service import (
    AssistantService,
)


def test_list_repository(
    tmp_path: Path,
) -> None:
    (tmp_path / "a.txt").touch()

    service = AssistantService()

    result = service.list_repository(
        str(tmp_path),
    )

    assert len(result) == 1


def test_read_repository_file(
    tmp_path: Path,
) -> None:
    file_path = tmp_path / "sample.txt"

    file_path.write_text(
        "developer assistant",
        encoding="utf-8",
    )

    service = AssistantService()

    result = service.read_repository_file(
        str(file_path),
    )

    assert result == "developer assistant"


def test_search_files(
    tmp_path: Path,
) -> None:
    (tmp_path / "a.py").touch()
    (tmp_path / "b.py").touch()

    service = AssistantService()

    result = service.search_files(
        str(tmp_path),
        "*.py",
    )

    assert len(result) == 2