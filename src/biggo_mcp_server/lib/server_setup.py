from logging import getLogger

from ..tools.price_history import (
    price_history_with_url,
)
from ..tools.product_search import product_search
from ..types.setting import BigGoMCPSetting
from .log import setup_logging
from .server import BigGoMCPServer

logger = getLogger(__name__)


def build_server(setting: BigGoMCPSetting) -> BigGoMCPServer:
    server = BigGoMCPServer(setting)
    setup_logging(setting.log_level)

    # Product Search
    server.tool(product_search)

    # Price History
    # server.tool(price_history_graph)
    # server.tool(price_history_with_history_id)
    server.tool(price_history_with_url)

    # Spec Search
    # server.tool(spec_indexes)
    # server.tool(spec_mapping)
    # server.tool(spec_search)

    return server


async def create_server(setting: BigGoMCPSetting) -> BigGoMCPServer:
    return build_server(setting)
