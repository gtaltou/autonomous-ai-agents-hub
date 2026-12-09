from app.mcp.fake_mcp_client import (
    FakeMCPClient,
)


def test_fake_mcp_lists_tools() -> None:
    client = FakeMCPClient()

    result = client.list_tools()

    assert len(result) == 3

    assert "list_directory" in result
    assert "read_file" in result
    assert "find_files" in result


def test_fake_mcp_execute() -> None:
    client = FakeMCPClient()

    result = client.execute(
        "read_file",
        {"path": "README.md"},
    )

    assert result["tool"] == "read_file"

    assert result["arguments"] == {
        "path": "README.md",
    }