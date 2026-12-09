from app.mcp.mcp_client import MCPClient


class FakeMCPClient(MCPClient):

    def list_tools(self) -> list:
        return [
            "list_directory",
            "read_file",
            "find_files",
        ]

    def execute(
        self,
        tool_name: str,
        arguments: dict,
    ):
        return {
            "tool": tool_name,
            "arguments": arguments,
        }