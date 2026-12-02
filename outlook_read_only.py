"""Expose only the Outlook MCP tools used by the inbox triage skill."""

import asyncio

from outlook_com_mcp.server import main, mcp


READ_ONLY_TOOLS = frozenset({
    "health_check",
    "list_folders",
    "list_mail",
    "search_mail",
    "read_mail",
})


if __name__ == "__main__":
    for tool in asyncio.run(mcp.list_tools()):
        if tool.name not in READ_ONLY_TOOLS:
            mcp.remove_tool(tool.name)
    main()
