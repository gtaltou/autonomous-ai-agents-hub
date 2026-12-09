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