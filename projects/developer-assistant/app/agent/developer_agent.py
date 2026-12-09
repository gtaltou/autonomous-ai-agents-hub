from app.services.assistant_service import (
    AssistantService,
)


class DeveloperAgent:
    def __init__(self) -> None:
        self.service = AssistantService()

    def list_repository(
        self,
        path: str,
    ) -> list[str]:
        return self.service.list_repository(path)

    def read_file(
        self,
        path: str,
    ) -> str:
        return self.service.read_repository_file(path)

    def find_files(
        self,
        path: str,
        pattern: str,
    ) -> list[str]:
        return self.service.search_files(
            path,
            pattern,
        )