assert(vim.v.errmsg == "", vim.v.errmsg)
assert(vim.g.lazy_did_setup and package.loaded.astronvim, "AstroNvim did not start")
local plugins = {}
for name, plugin in pairs(require("lazy.core.config").plugins) do
  assert(not require("lazy.core.plugin").has_errors(plugin), name .. " failed")
  if plugin.url then
    plugins[name] = plugin.dir
  end
end
vim.fn.writefile({ vim.json.encode(plugins) }, "plugins.json")
vim.cmd("qa!")
