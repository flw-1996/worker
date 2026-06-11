# MCP Server Collection

This directory contains MCP (Model Context Protocol) servers for different agents.

## Available Servers

### Individual Servers (STDIO)
- `DocsQuery_server.py` - Query MUM and 3GPP agents
- `ISAC_server.py` - ISAC system operations
- `OA_server.py` - Office Automation (MUM queries + PPT generation)

### Unified HTTP Server
- `unified_server_http.py` - All three servers in one HTTP service

## Usage

### STDIO Mode (No manual startup required, but see below for manual startup options)
```bash
# DocsQuery server
python DocsQuery_server.py

# ISAC server  
python ISAC_server.py

# OA server
python OA_server.py
```

### HTTP Mode (manual startup required)
```bash
# Start unified HTTP server
python unified_server_http.py --port 8000
```

## HTTP Endpoints

When running in HTTP mode, the following endpoints are available:

- **DocsQuery Agent**: `http://127.0.0.1:8000/mcp/DocsQuery/sse`
  - Tools: `query_mum`, `query_3gpp`
  
- **ISAC Agent**: `http://127.0.0.1:8000/mcp/ISAC/sse`  
  - Tools: `query_isac`, `realbox_replay`
  
- **OA Agent**: `http://127.0.0.1:8000/mcp/OA/sse`
  - Tools: `query_mum`, `ppt_generate`

## Configuration

- STDIO config: `../mcp_client/mcp_stdio_config.json`
- HTTP config: `../mcp_client/mcp_http_config.json`