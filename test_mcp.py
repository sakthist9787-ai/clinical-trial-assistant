import asyncio
import sys
from pathlib import Path
from mcp import Client, StdioServerParameters, stdio_client

# tool, values to send, text that must appear in the result
TESTS = [
    ("check_visit_window", {"study": "ABC-101", "visit": 2, "day": 19}, "Day 19 is OUTSIDE"),
    ("check_visit_window", {"study": "DEF-202", "visit": 2, "day": 32}, "Day 32 is WITHIN"),
    ("search_protocol", {"question": "Can night shift workers join DEF-202?"}, "Night shift workers cannot join"),
    ("search_protocol", {"question": "What is the visit schedule for XYZ-999?"}, "NOT FOUND"),
]

async def main():
    # Start the server as a separate program, the way a real MCP app does
    folder = Path(__file__).parent
    server = StdioServerParameters(command=sys.executable, args=[str(folder / "mcp_server.py")])
    async with Client(stdio_client(server)) as client:
        tools = await client.list_tools()
        print("Tools found:", [t.name for t in tools.tools])

        passed = 0
        for name, values, text in TESTS:
            result = await client.call_tool(name, values)
            reply = result.content[0].text
            ok = text in reply
            passed += ok
            print(f"\n{'PASS' if ok else 'FAIL'} - {name} {values}")
            print(reply)
        print(f"\nPassed {passed} of {len(TESTS)}")

asyncio.run(main())