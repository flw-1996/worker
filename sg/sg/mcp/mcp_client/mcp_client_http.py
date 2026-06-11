#!/usr/bin/env python3
"""
MCP Client for eSoluGen - HTTP Transport
"""

import asyncio
import sys
import json
from pathlib import Path
from typing import Dict, List, Optional, Any
from dataclasses import dataclass
from enum import Enum

# Official MCP library
from mcp import ClientSession
from mcp.client.sse import sse_client
from mcp.types import Tool, CallToolResult, ListToolsResult

class MCPServerStatus(Enum):
    DISCONNECTED = "disconnected"
    CONNECTED = "connected"
    ERROR = "error"

@dataclass
class MCPServer:
    name: str
    url: str
    status: MCPServerStatus = MCPServerStatus.DISCONNECTED
    tools: List[Tool] = None
    
    def __post_init__(self):
        if self.tools is None:
            self.tools = []

class MCPClient:
    def __init__(self, io):
        self.io = io
        self.current_server = None
        self.current_session = None
        self.available_servers = self._discover_servers()
        self._loop = None
    
    def _discover_servers(self) -> Dict[str, MCPServer]:
        """Discover available MCP servers from config file"""
        servers = {}
        config_path = Path(__file__).parent / "mcp_http_config.json"
        
        try:
            if config_path.exists():
                with open(config_path, 'r', encoding='utf-8') as f:
                    config = json.load(f)
                    
                for server_id, server_config in config.get("servers", {}).items():
                    if server_config.get("transport") == "http":
                        servers[server_id] = MCPServer(
                            name=server_config["name"],
                            url=server_config["url"]
                        )
            else:
                raise FileNotFoundError(f"MCP servers config file not found: {config_path}")
        except Exception as e:
            self.io.tool_error(f"Error loading config: {str(e)}")
            
        return servers
    
    def list_servers(self) -> List[str]:
        """List available MCP servers"""
        return list(self.available_servers.keys())
    
    def connect_to_server(self, server_name: str) -> bool:
        """Connect to specified MCP server"""
        if server_name not in self.available_servers:
            self.io.tool_error(f"Server '{server_name}' not found")
            return False
        
        server = self.available_servers[server_name]
        
        try:
            self.io.tool_output(f"Connecting to {server_name} server...")
            self.io.tool_output(f"Please make sure the server is running at {server.url}")
            
            # Use asyncio to run connection
            if self._loop is None:
                self._loop = asyncio.new_event_loop()
                asyncio.set_event_loop(self._loop)
            
            success = self._loop.run_until_complete(self._async_connect(server))
            
            if success:
                self.current_server = server_name
                server.status = MCPServerStatus.CONNECTED
                self.io.tool_output(f"Successfully connected to {server_name}")
                return True
            else:
                server.status = MCPServerStatus.ERROR
                return False
                
        except Exception as e:
            server.status = MCPServerStatus.ERROR
            self.io.tool_error(f"Error connecting to {server_name}: {str(e)}")
            return False
    
    async def _async_connect(self, server: MCPServer) -> bool:
        """Asynchronously connect to server"""
        try:
            # Create HTTP client connection
            sse_url = server.url + "/sse"
            async with sse_client(sse_url) as (read_stream, write_stream):
                async with ClientSession(read_stream, write_stream) as session:
                    # Initialize connection
                    result = await session.initialize()
                    self.io.tool_output("Initialize successful")
                    
                    # Fetch tools list
                    await self._fetch_tools_async(session, server)
                    
                    return True
                    
        except Exception as e:
            self.io.tool_error(f"Async connect error: {str(e)}")
            return False
    
    async def _fetch_tools_async(self, session: ClientSession, server: MCPServer):
        """Asynchronously fetch tools list"""
        try:
            result: ListToolsResult = await session.list_tools()
            server.tools = result.tools or []
            self.io.tool_output(f"Found {len(server.tools)} tools")
        except Exception as e:
            self.io.tool_error(f"Error fetching tools: {str(e)}")
            server.tools = []
    
    def fetch_tools(self) -> bool:
        """Fetch tools list from current connected server"""
        if not self.current_server or self.current_server not in self.available_servers:
            self.io.tool_error("No server connected")
            return False
        
        server = self.available_servers[self.current_server]
        
        # Simplified handling due to connection management complexity
        # Tools list is already fetched during connection
        if server.tools:
            self.io.tool_output(f"Found {len(server.tools)} tools")
            return True
        else:
            self.io.tool_error("No tools available")
            return False
    
    def get_current_server_tools(self) -> List[Dict[str, Any]]:
        """Get tools list from current connected server"""
        if not self.current_server or self.current_server not in self.available_servers:
            return []
        
        server = self.available_servers[self.current_server]
        # Convert Tool objects to dictionary format
        return [
            {
                "name": tool.name,
                "description": tool.description,
                "inputSchema": tool.inputSchema if tool.inputSchema else {}
            }
            for tool in server.tools
        ]
    
    def call_tool(self, tool_name: str, arguments: Dict[str, Any]) -> str:
        """Call MCP tool"""
        if not self.current_server:
            return "No MCP server connected"
        
        try:
            # Use asyncio to run tool call
            result = self._loop.run_until_complete(self._async_call_tool(tool_name, arguments))
            return result
        except Exception as e:
            return f"Error calling tool: {str(e)}"
    
    async def _async_call_tool(self, tool_name: str, arguments: Dict[str, Any]) -> str:
        """Asynchronously call tool"""
        server = self.available_servers[self.current_server]
        
        try:
            # Re-establish HTTP connection to call tool
            sse_url = server.url + "/sse"
            async with sse_client(sse_url) as (read_stream, write_stream):
                async with ClientSession(read_stream, write_stream) as session:
                    # Initialize connection
                    await session.initialize()
                    
                    # Call tool
                    result: CallToolResult = await session.call_tool(tool_name, arguments)
                    
                    if result.isError:
                        return f"Tool error: {result.content[0].text if result.content else 'Unknown error'}"
                    else:
                        return result.content[0].text if result.content else "No response"
                        
        except Exception as e:
            return f"Error in async tool call: {str(e)}"
    
    def disconnect(self):
        """Disconnect current connection"""
        if self.current_server:
            server = self.available_servers[self.current_server]
            server.status = MCPServerStatus.DISCONNECTED
            server.tools = []
            self.current_server = None
            self.current_session = None
            self.io.tool_output("Disconnected from MCP server")
    
    def is_connected(self) -> bool:
        """Check if connected to server"""
        return self.current_server is not None
    
    def get_current_server_name(self) -> Optional[str]:
        """Get current connected server name"""
        return self.current_server