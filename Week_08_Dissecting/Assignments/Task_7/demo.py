"""Verify tool discovery and calls through a real MCP stdio connection."""

import asyncio
import json
from pathlib import Path
import sys

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client


async def main() -> None:
    server = StdioServerParameters(
        command=sys.executable,
        args=[str(Path(__file__).with_name("server.py").resolve())],
    )
    async with stdio_client(server) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()
            catalogue = await session.list_tools()
            names = [tool.name for tool in catalogue.tools]
            if names != ["add"]:
                raise RuntimeError(f"Expected only the add tool, got {names}")
            print(f"Discovered tools: {', '.join(names)}")

            for a, b, expected in [(7, 5, 12), (-7, 5, -2), (0, 0, 0)]:
                result = await session.call_tool("add", {"a": a, "b": b})
                values = [
                    json.loads(block.text)
                    for block in result.content
                    if block.type == "text"
                ]
                if result.isError or values != [expected]:
                    raise RuntimeError(f"Unexpected MCP result: {result}")
                print(f"add(a={a}, b={b}) -> {values[0]}")

            invalid = await session.call_tool("add", {"a": "invalid", "b": 5})
            if not invalid.isError:
                raise RuntimeError("Expected an MCP tool error for invalid input")
            print("Invalid integer input -> MCP tool error (expected)")
            print("PASS: MCP discovery, tool calls, and input validation")


if __name__ == "__main__":
    asyncio.run(main())
