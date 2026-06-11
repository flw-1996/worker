#!/usr/bin/env python3
"""
MCP Client for eSoluGen - STDIO Transport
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
from mcp.client.stdio import StdioServerParameters, stdio_client, get_default_environment
from mcp.types import Tool, CallToolResult, ListToolsResult

class MCPServerStatus(Enum):
    DISCONNECTED = "disconnected"
    CONNECTED = "connected"
    ERROR = "error"

@dataclass
class MCPServer:
    name: str
    command: List[str]
    cwd: Optional[str] = None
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
        """Discover available MCP servers"""
        servers = {}

        try:
            # Add server directory to Python path
            server_dir = Path(__file__).parent.parent / "mcp_server"
            if str(server_dir) not in sys.path:
                sys.path.insert(0, str(server_dir))

            # Import unified server
            import unified_server
            import inspect

            # Unified server
            unified_path = Path(inspect.getfile(unified_server)).resolve()
            servers["unified"] = MCPServer(
                name="unified",
                command=[sys.executable, str(unified_path)],
                cwd=str(unified_path.parent)
            )

        except ImportError as e:
            self.io.tool_error(f"Error importing unified server: {str(e)}")
        except Exception as e:
            self.io.tool_error(f"Error discovering servers: {str(e)}")

        return servers

    def list_servers(self) -> List[str]:
        """List available MCP servers"""
        return list(self.available_servers.keys())

    def connect_to_server(self, server_name: str, silent: bool = False) -> bool:
        """Connect to specified MCP server"""
        if server_name not in self.available_servers:
            if not silent:
                self.io.tool_error(f"Server '{server_name}' not found")
            return False

        server = self.available_servers[server_name]

        try:
            if not silent:
                self.io.tool_output(f"Connecting to {server_name} server...")

            # Use asyncio to run connection
            if self._loop is None:
                self._loop = asyncio.new_event_loop()
                asyncio.set_event_loop(self._loop)

            success = self._loop.run_until_complete(self._async_connect(server, silent))

            if success:
                self.current_server = server_name
                server.status = MCPServerStatus.CONNECTED
                if not silent:
                    self.io.tool_output(f"Successfully connected to {server_name}")
                return True
            else:
                server.status = MCPServerStatus.ERROR
                return False

        except Exception as e:
            server.status = MCPServerStatus.ERROR
            if not silent:
                self.io.tool_error(f"Error connecting to {server_name}: {str(e)}")
            return False

    async def _async_connect(self, server: MCPServer, silent: bool = False) -> bool:
        """Asynchronously connect to server"""
        try:
            # Create stdio server parameters
            server_params = StdioServerParameters(
                command=server.command[0],
                args=server.command[1:],
                env=get_default_environment(),
                cwd=server.cwd
            )

            # Create stdio client connection
            async with stdio_client(server_params) as (read_stream, write_stream):
                # Create client session
                async with ClientSession(read_stream, write_stream) as session:
                    # Initialize connection
                    result = await session.initialize()
                    if not silent:
                        self.io.tool_output("Initialize successful")

                    # Fetch tools list
                    await self._fetch_tools_async(session, server, silent)

                    return True

        except Exception as e:
            if not silent:
                self.io.tool_error(f"Async connect error: {str(e)}")
            return False

    async def _fetch_tools_async(self, session: ClientSession, server: MCPServer, silent: bool = False):
        """Asynchronously fetch tools list"""
        try:
            result: ListToolsResult = await session.list_tools()
            server.tools = result.tools or []
            if not silent:
                self.io.tool_output(f"Found {len(server.tools)} tools")
        except Exception as e:
            if not silent:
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
        """Call tool"""
        if not self.current_server:
            return "No server connected"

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
            # Re-establish connection to call tool
            server_params = StdioServerParameters(
                command=server.command[0],
                args=server.command[1:],
                env=get_default_environment(),
                cwd=server.cwd
            )

            async with stdio_client(server_params) as (read_stream, write_stream):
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
            # Don't show disconnect message

    def is_connected(self) -> bool:
        """Check if connected to server"""
        return self.current_server is not None

    def get_current_server_name(self) -> Optional[str]:
        """Get current connected server name"""
        return self.current_server

