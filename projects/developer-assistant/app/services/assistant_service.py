from app.tools.filesystem_tools import (
    find_files,
    list_directory,
    read_file,
)


class AssistantService:
    def list_repository(
        self,
        path: str,
    ) -> list[str]:
        return list_directory(path)

    def read_repository_file(
        self,
        path: str,
    ) -> str:
        return read_file(path)

    def search_files(
        self,
        path: str,
        pattern: str,
    ) -> list[str]:
        return find_files(path, pattern)