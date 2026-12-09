from abc import ABC
from abc import abstractmethod


class MCPClient(ABC):

    @abstractmethod
    def list_tools(self) -> list:
        pass

    @abstractmethod
    def execute(
        self,
        tool_name: str,
        arguments: dict,
    ):
        pass