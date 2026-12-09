import unittest
from pathlib import Path
import sys

class MCPTests(unittest.IsolatedAsyncioTestCase):
    async def test_stdio_tool_roundtrip(self):
        from mcp import ClientSession, StdioServerParameters
        from mcp.client.stdio import stdio_client
        params = StdioServerParameters(command=sys.executable, args=[str(Path(__file__).with_name("mcp_server.py"))])
        async with stdio_client(params) as (read, write):
            async with ClientSession(read, write) as session:
                await session.initialize()
                listed = await session.list_tools()
                self.assertIn("search_reference", [tool.name for tool in listed.tools])
                result = await session.call_tool("search_reference", {"query":"invoice totals"})
                self.assertFalse(result.isError)
                self.assertIn("billing", str(result.content))

if __name__ == "__main__":
    unittest.main()
