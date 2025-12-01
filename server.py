
import argparse
from mcp.server.fastmcp import FastMCP
from typing import Any, Dict
from plugin_manager import PluginManager

class server:
	def __init__(self):
		self.mcp = FastMCP("ComNet")
		self.plugin_manager = PluginManager()
		print(self.mcp.tool())
	
	def run(self, args: Dict[Any, Any]):
		self.mcp.run(args.server_type) # type: ignore
	
	async def register_plugin(self, name: str, plugin: Any):
		self.plugin_manager.register_plugin(name, plugin(name, self.mcp.tool))
		print(await self.mcp.list_tools())

	def unregister_plugin(self, name: str):
		self.plugin_manager.unregister_plugin(name)