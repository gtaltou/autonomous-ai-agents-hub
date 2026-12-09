from pathlib import Path

from app.agent.developer_agent import (
    DeveloperAgent,
)


def test_agent_creation() -> None:
    agent = DeveloperAgent()

    assert agent is not None


def test_agent_list_repository(
    tmp_path: Path,
) -> None:
    (tmp_path / "file.txt").touch()

    agent = DeveloperAgent()

    result = agent.list_repository(
        str(tmp_path),
    )

    assert len(result) == 1


def test_agent_read_file(
    tmp_path: Path,
) -> None:
    file_path = tmp_path / "sample.txt"

    file_path.write_text(
        "developer assistant",
        encoding="utf-8",
    )

    agent = DeveloperAgent()

    result = agent.read_file(
        str(file_path),
    )

    assert result == "developer assistant"


def test_agent_find_files(
    tmp_path: Path,
) -> None:
    (tmp_path / "a.py").touch()
    (tmp_path / "b.py").touch()

    agent = DeveloperAgent()

    result = agent.find_files(
        str(tmp_path),
        "*.py",
    )

    assert len(result) == 2