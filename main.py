from server import server
import argparse
# from plugins.Gmail import GmailPlugin
from base_plugin import base_plugin

serve = server()
serve.register_plugin("Gmail", base_plugin)

parser = argparse.ArgumentParser(description="Start the ComNet server.")
parser.add_argument(
        "--server_type", type=str, default="sse", choices=["sse", "stdio"]
    )

args = parser.parse_args()
serve.run(args)