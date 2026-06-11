The MCP client supports multiple transport methods:

### STDIO Transport
For STDIO transport (used with aider integration), modify the import in `aider/commands.py`:

```python
from sg.mcp.mcp_client.mcp_client_stdio import MCPClient
```

### HTTP Transport  
For HTTP transport, modify the import in `aider/commands.py`:

```python
from sg.mcp.mcp_client.mcp_client_http import MCPClient
```

### FastMCP HTTP Transport
For FastMCP HTTP transport (used for L2 config and other FastMCP tools):

```python
from sg.mcp.mcp_client.mcp_client_fastmcp import FastMCPClient
```

Configuration file: `mcp_fastmcp_config.json`
- `server.url`: FastMCP server URL (default: `http://localhost:34000`)
- `tool_display_names`: Maps actual tool names to display names in CLI