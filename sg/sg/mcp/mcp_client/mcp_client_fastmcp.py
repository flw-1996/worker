#!/usr/bin/env python3
"""
MCP Client for eSoluGen - FastMCP HTTP Transport
Connects to FastMCP servers using HTTP protocol
"""

import asyncio
import json
from typing import Any, Dict, List, Optional
from dataclasses import dataclass, field
from enum import Enum
from pathlib import Path

from fastmcp import Client


class FastMCPServerStatus(Enum):
    DISCONNECTED = "disconnected"
    CONNECTED = "connected"
    ERROR = "error"


@dataclass
class FastMCPTool:
    """Tool definition from FastMCP server"""
    name: str
    description: str
    input_schema: Dict[str, Any] = field(default_factory=dict)
    # Display name for CLI (can be different from actual tool name)
    display_name: Optional[str] = None

    def get_display_name(self) -> str:
        """Get the name to display in CLI"""
        return self.display_name or self.name


@dataclass
class FastMCPServer:
    """FastMCP server configuration"""
    name: str
    url: str
    status: FastMCPServerStatus = FastMCPServerStatus.DISCONNECTED
    tools: List[FastMCPTool] = field(default_factory=list)
    # Tool name mappings: actual_name -> display_name
    tool_display_names: Dict[str, str] = field(default_factory=dict)


class FastMCPClient:
    """
    FastMCP HTTP Client for eSoluGen
    Connects to FastMCP servers and provides tool execution
    """

    def __init__(self, io, server_url: str = None):
        self.io = io
        self.server_url = server_url
        self.server: Optional[FastMCPServer] = None
        self._loop = None
        self._load_config()

    def _load_config(self):
        """Load FastMCP server configuration from config file"""
        config_path = Path(__file__).parent / "mcp_fastmcp_config.json"

        try:
            if config_path.exists():
                with open(config_path, 'r', encoding='utf-8') as f:
                    config = json.load(f)

                server_config = config.get("server", {})
                tool_mappings = config.get("tool_display_names", {})

                # Use config URL if not provided in constructor
                if not self.server_url:
                    self.server_url = server_config.get("url", "http://localhost:34000")

                self.server = FastMCPServer(
                    name=server_config.get("name", "fastmcp-server"),
                    url=self.server_url,
                    tool_display_names=tool_mappings
                )
            else:
                # Default configuration
                if not self.server_url:
                    self.server_url = "http://localhost:34000"

                self.server = FastMCPServer(
                    name="fastmcp-server",
                    url=self.server_url,
                    tool_display_names={
                        "l2-config-generation-and-apply": "l2-config"
                    }
                )
        except Exception as e:
            if self.io:
                self.io.tool_error(f"Error loading FastMCP config: {str(e)}")
            # Fallback to defaults
            if not self.server_url:
                self.server_url = "http://localhost:34000"
            self.server = FastMCPServer(
                name="fastmcp-server",
                url=self.server_url
            )

    def _get_event_loop(self):
        """Get or create event loop"""
        if self._loop is None or self._loop.is_closed():
            try:
                self._loop = asyncio.get_event_loop()
                if self._loop.is_closed():
                    self._loop = asyncio.new_event_loop()
                    asyncio.set_event_loop(self._loop)
            except RuntimeError:
                self._loop = asyncio.new_event_loop()
                asyncio.set_event_loop(self._loop)
        return self._loop

    def connect(self, silent: bool = False) -> bool:
        """Connect to FastMCP server and fetch tools"""
        try:
            loop = self._get_event_loop()
            success = loop.run_until_complete(self._async_connect(silent))
            return success
        except Exception as e:
            if not silent and self.io:
                self.io.tool_error(f"FastMCP connection error: {str(e)}")
            self.server.status = FastMCPServerStatus.ERROR
            return False

    async def _async_connect(self, silent: bool = False) -> bool:
        """Asynchronously connect to FastMCP server"""
        try:
            client = Client(self.server_url, timeout=10.0)

            async with asyncio.timeout(10):
                async with client:
                    # Test connection with ping
                    await asyncio.wait_for(client.ping(), timeout=3.0)

                    if not silent and self.io:
                        self.io.tool_output(f"Connected to FastMCP server")

                    # Fetch tools
                    tools = await client.list_tools()
                    self.server.tools = []

                    for tool in tools:
                        name = getattr(tool, 'name', 'Unknown')
                        description = getattr(tool, 'description', 'No description')
                        input_schema = getattr(tool, 'inputSchema', {})

                        # Get display name from mapping
                        display_name = self.server.tool_display_names.get(name, None)

                        self.server.tools.append(FastMCPTool(
                            name=name,
                            description=description,
                            input_schema=input_schema,
                            display_name=display_name
                        ))

                    self.server.status = FastMCPServerStatus.CONNECTED
                    return True

        except asyncio.TimeoutError:
            if not silent and self.io:
                self.io.tool_error("FastMCP connection timeout")
            self.server.status = FastMCPServerStatus.ERROR
            return False
        except Exception as e:
            if not silent and self.io:
                self.io.tool_error(f"FastMCP connect error: {str(e)}")
            self.server.status = FastMCPServerStatus.ERROR
            return False

    def get_tools(self) -> List[Dict[str, Any]]:
        """Get tools list in standard format"""
        if not self.server or not self.server.tools:
            return []

        return [
            {
                "name": tool.get_display_name(),
                "actual_name": tool.name,
                "description": tool.description,
                "inputSchema": tool.input_schema
            }
            for tool in self.server.tools
        ]

    def call_tool(self, tool_name: str, arguments: Dict[str, Any]) -> str:
        """Call a tool on the FastMCP server"""
        try:
            loop = self._get_event_loop()
            result = loop.run_until_complete(self._async_call_tool(tool_name, arguments))
            return result
        except Exception as e:
            return f"Error calling FastMCP tool: {str(e)}"

    async def _async_call_tool(self, tool_name: str, arguments: Dict[str, Any]) -> str:
        """Asynchronously call a tool"""
        try:
            # Find actual tool name if display name was provided
            actual_name = tool_name
            for tool in self.server.tools:
                if tool.get_display_name() == tool_name or tool.name == tool_name:
                    actual_name = tool.name
                    break

            client = Client(self.server_url, timeout=30.0)

            async with asyncio.timeout(60):
                async with client:
                    response = await client.call_tool(actual_name, arguments)

                    # Handle MCP standard format
                    if hasattr(response, 'content') and isinstance(response.content, list) and len(response.content) > 0:
                        return response.content[0].text if hasattr(response.content[0], 'text') else str(response.content[0])
                    return str(response.content) if hasattr(response, 'content') else "No response"

        except asyncio.TimeoutError:
            return "FastMCP tool call timeout"
        except Exception as e:
            return f"FastMCP tool error: {str(e)}"

    def disconnect(self):
        """Disconnect from server"""
        if self.server:
            self.server.status = FastMCPServerStatus.DISCONNECTED
            self.server.tools = []

    def is_connected(self) -> bool:
        """Check if connected to server"""
        return self.server and self.server.status == FastMCPServerStatus.CONNECTED
