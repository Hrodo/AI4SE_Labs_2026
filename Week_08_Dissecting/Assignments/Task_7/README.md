# Task 7: local MCP server

Assumption: one integer addition tool is sufficient for the assignment.
The server uses the official MCP Python SDK and stdio transport. It exposes
exactly one tool, `add(a: int, b: int) -> int`. No credentials are required.

## Install and verify

Run these PowerShell commands from the repository root (Python 3.10+):

```powershell
python -m venv Week_08_Dissecting/Assignments/Task_7/.venv
```

```powershell
Week_08_Dissecting/Assignments/Task_7/.venv/Scripts/python.exe -m pip install -r Week_08_Dissecting/Assignments/Task_7/requirements.txt
```

```powershell
Week_08_Dissecting/Assignments/Task_7/.venv/Scripts/python.exe Week_08_Dissecting/Assignments/Task_7/demo.py
```

`demo.py` launches the server as a subprocess, initializes an MCP session,
discovers the tool, and calls it through MCP. It checks positive numbers,
negative numbers, zero, and invalid input. It exits with an error on failure.
This verifies the protocol connection; it does not demonstrate a native
tool call from the coding assistant's tool catalogue.

Verified with Python 3.13.12 and MCP SDK 1.30.0. The assistant ran the
client from its terminal tool and observed this output (exit code 0):

```text
Discovered tools: add
add(a=7, b=5) -> 12
add(a=-7, b=5) -> -2
add(a=0, b=0) -> 0
Invalid integer input -> MCP tool error (expected)
PASS: MCP discovery, tool calls, and input validation
```

## Connect Codex

From the repository root, register the server using absolute paths:

```powershell
$task7Python = (Resolve-Path Week_08_Dissecting/Assignments/Task_7/.venv/Scripts/python.exe).Path
$task7Server = (Resolve-Path Week_08_Dissecting/Assignments/Task_7/server.py).Path
codex mcp add week08-task7 -- $task7Python $task7Server
codex mcp list
```

This updates the local Codex MCP configuration. Start a new Codex session
with the server enabled, then ask:

> Use the week08-task7 MCP server's add tool to add 7 and 5.

The result should be `12`. Save the assistant's actual tool call and result
in the submission as evidence for the assignment. This native assistant
demonstration remains to be performed after registration.

The assistant launches the server automatically. Running `server.py`
manually waits for MCP messages on stdin; it has no interactive prompt.
Keep application prints off the server's stdout, which carries MCP messages.

## Files

- `server.py`: MCP server and its single tool.
- `requirements.txt`: SDK dependency.
- `demo.py`: repeatable integration verification.
- `README.md`: installation, verification, and assistant setup.

References: [official MCP Python SDK](https://github.com/modelcontextprotocol/python-sdk/tree/v1.x)
and [Codex MCP configuration](https://developers.openai.com/codex/mcp/).
