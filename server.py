import sys
from pathlib import Path

_SRC = Path(__file__).resolve().parent / "src"
if str(_SRC) not in sys.path:
    sys.path.insert(0, str(_SRC))

from biggo_mcp_server.lib.server_setup import build_server
from biggo_mcp_server.types.setting import BigGoMCPSetting

mcp = build_server(BigGoMCPSetting())

if __name__ == "__main__":
    mcp.run()
