from pathlib import Path

def list_directory(path: str) -> list[str]:
    """Return directory contents."""

    directory = Path(path)

    if not directory.exists():
        return []

    return sorted(
        [item.name for item in directory.iterdir()]
    )


def read_file(path: str) -> str:
    """Read file contents."""

    file_path = Path(path)

    if not file_path.exists():
        raise FileNotFoundError(path)

    return file_path.read_text(encoding="utf-8")


def file_exists(path: str) -> bool:
    """Return True if file exists."""

    return Path(path).is_file()


def directory_exists(path: str) -> bool:
    """Return True if directory exists."""

    return Path(path).is_dir()


def find_files(
    path: str,
    pattern: str,
) -> list[str]:
    """Find files matching pattern."""

    root = Path(path)

    if not root.exists():
        return []

    return sorted(
        [
            str(file)
            for file in root.rglob(pattern)
        ]
    )
    
def test_file_exists_returns_true(
    tmp_path: Path,
) -> None:
    file_path = tmp_path / "test.txt"

    file_path.touch()

    assert file_exists(str(file_path))


def test_file_exists_returns_false() -> None:
    assert not file_exists("missing.txt")


def test_directory_exists_returns_true(
    tmp_path: Path,
) -> None:
    assert directory_exists(str(tmp_path))


def test_directory_exists_returns_false() -> None:
    assert not directory_exists("missing-folder")


def test_find_files_returns_matches(
    tmp_path: Path,
) -> None:
    (tmp_path / "a.py").touch()
    (tmp_path / "b.py").touch()
    (tmp_path / "c.txt").touch()

    result = find_files(
        str(tmp_path),
        "*.py",
    )

    assert len(result) == 2


def test_find_files_unknown_path() -> None:
    result = find_files(
        "unknown",
        "*.py",
    )

    assert result == []    