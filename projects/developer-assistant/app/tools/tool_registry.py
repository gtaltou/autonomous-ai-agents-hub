from app.tools.filesystem_tools import (
    find_files,
    list_directory,
    read_file,
)


class ToolRegistry:
    @staticmethod
    def list_directory(path: str):
        return list_directory(path)

    @staticmethod
    def read_file(path: str):
        return read_file(path)

    @staticmethod
    def find_files(
        path: str,
        pattern: str,
    ):
        return find_files(path, pattern)
