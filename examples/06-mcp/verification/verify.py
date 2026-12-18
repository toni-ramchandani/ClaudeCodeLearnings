"""Presenter-owned independent oracle; run with candidate venv Python."""
import asyncio
import json
from pathlib import Path
import subprocess
import sys
import unittest

ROOT = Path(sys.argv[1]).resolve()
EXPECTED = json.loads(Path(__file__).with_name("expected.json").read_text(encoding="utf-8"))

class AuthorityTests(unittest.TestCase):
    def test_cli(self):
        result = subprocess.run([sys.executable, "-B", str(ROOT / "authority.py"), "typing-live", "demo-r1"], capture_output=True, text=True, timeout=10)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(json.loads(result.stdout), EXPECTED)

    def test_unknown(self):
        for project, revision in [("typing-live", "unknown"), ("other", "demo-r1"), ("", "")]:
            with self.subTest(project=project, revision=revision):
                result = subprocess.run([sys.executable, "-B", str(ROOT / "authority.py"), project, revision], capture_output=True, text=True, timeout=10)
                self.assertEqual(result.returncode, 2)
                self.assertEqual(result.stdout, "")

async def probe():
    from mcp import ClientSession, StdioServerParameters
    from mcp.client.stdio import stdio_client
    params = StdioServerParameters(command=sys.executable, args=["-B", str(ROOT / "server.py")])
    async with stdio_client(params) as (read, write):
        async with ClientSession(read, write) as session:
            init = await session.initialize()
            print("Negotiated protocol:", init.protocolVersion)
            inventory = await session.list_tools()
            assert {t.name for t in inventory.tools} == {"get_quality_status"}
            tool = inventory.tools[0]
            assert set(tool.inputSchema["required"]) == {"project", "revision"}
            assert tool.outputSchema is not None
            result = await session.call_tool("get_quality_status", {"project":"typing-live","revision":"demo-r1"})
            assert not result.isError, result
            assert result.structuredContent == EXPECTED, result
            print("Known revision:", result.structuredContent)
            for args in [{"project":"typing-live","revision":"unknown"}, {"project":"other","revision":"demo-r1"}, {"project":"typing-live"}]:
                result = await session.call_tool("get_quality_status", args)
                assert result.isError, result
            print("MCP probe PASS")

if __name__ == "__main__":
    suite = unittest.defaultTestLoader.loadTestsFromTestCase(AuthorityTests)
    if not unittest.TextTestRunner(verbosity=2).run(suite).wasSuccessful():
        sys.exit(1)
    if "--mcp" in sys.argv[2:]:
        asyncio.run(asyncio.wait_for(probe(), timeout=45))
