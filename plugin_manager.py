class PluginManager():
	def __init__(self):
		self.plugins = {}

	def register_plugin(self, name:str, plugin:object):
		"""Register a new plugin with the given name."""
		self.plugins[name] = plugin

	def unregister_plugin(self, name:str):
		"""Unregister the plugin with the given name."""
		if name in self.plugins:
			del self.plugins[name]

	def get_plugin(self, name:str):
		"""Retrieve a plugin by its name."""
		return self.plugins.get(name, None)
	
	def get_metadata(self, name:str):
		"""Get metadata of the specified plugin."""
		plugin = self.get_plugin(name)
		if plugin:
			return plugin.plugin_info()
		return None

	def list_plugins(self):
		"""List all registered plugins."""
		return list(self.plugins.keys())