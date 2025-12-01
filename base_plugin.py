from typing import Any

class base_plugin:
	def __init__(self, name:str, mcp:Any):
		self.name = name
		self.mcp = mcp

	def plugin_info(self) -> dict[Any, Any]:
		"""Return basic information about the plugin."""
		return {
			"name": self.name,
			"description": self.description
		}
	
	def register(self, desctiption, fn):
		self.mcp(fn)

	def unregister_method(self):
		"""Unregister plugin methods from the MCP server."""
		pass

	def unregister_method_all(self):
		pass

	def __del__(self):
		self.unregister_method_all()