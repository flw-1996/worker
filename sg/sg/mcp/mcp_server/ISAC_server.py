#!/usr/bin/env python3
"""
ISAC Server - MCP Server with query_isac & realbox_replay
"""

import asyncio
import aiohttp
import json
from typing import List, Dict, Any
from mcp.server import Server
from mcp.types import Tool, TextContent

# MCP server
server = Server("ISAC-server-mcp")

# Separate chat histories for each agent
isac_chat_history = []
realbox_chat_history = []

# config
from config import PF_API_CONFIG
PF_API_URL = f"{PF_API_CONFIG['base_url']}{PF_API_CONFIG['chat_endpoint']}"

async def call_pf_api(question: str, agent_type: str, chat_history: List[Dict]) -> str:
    """call Prompt Flow API"""
    try:
        api_payload = {
            "question": question,
            "agent": agent_type,
            "chat_history": chat_history
        }
        
        async with aiohttp.ClientSession() as session:
            async with session.post(
                PF_API_URL,
                headers={"Content-Type": "application/json"},
                json=api_payload,
                timeout=aiohttp.ClientTimeout(total=PF_API_CONFIG['timeout'])
            ) as response:
                if response.status == 200:
                    result = await response.json()
                    return result.get("answer", "No answer received.")
                else:
                    error_text = await response.text()
                    return f"PF API error ({response.status}): {error_text}"
                    
    except aiohttp.ClientError as e:
        return f"network request failed: {str(e)}"
    except Exception as e:
        return f"call PF API error: {str(e)}"

@server.list_tools()
async def list_tools():
    return [
        Tool(
            name="query_isac",
            description="Query isac agent for isac-related questions",
            inputSchema={
                "type": "object",
                "properties": {
                    "question": {"type": "string", "description": "isac-related questions"}
                }
            }
        ),
        Tool(
            name="realbox_replay",
            description="Execute a Realbox operation including listing scenarios, executing replays, or general questions",
            inputSchema={
                "type": "object",
                "properties": {
                    "question": {"type": "string", "description": "user's request for Realbox operations"}
                }
            }
        )
    ]

@server.call_tool()
async def call_tool(name, arguments):
    global isac_chat_history, realbox_chat_history
    
    try:
        if name == "query_isac":
            question = arguments["question"]
            answer = await call_pf_api(question, "isac", isac_chat_history)
            
            isac_chat_history.append({"type": "human", "human": question, "ai": ""})
            isac_chat_history.append({"type": "ai", "human": "", "ai": answer})
            
            return [TextContent(type="text", text=answer)]
            
        elif name == "realbox_replay":
            question = arguments["question"]
            answer = await call_pf_api(question, "realbox", realbox_chat_history)
            
            realbox_chat_history.append({"type": "human", "human": question, "ai": ""})
            realbox_chat_history.append({"type": "ai", "human": "", "ai": answer})
            
            return [TextContent(type="text", text=answer)]
            
    except Exception as e:
        return [TextContent(type="text", text=f"Error: {str(e)}")]

# Export init options for unified server
from mcp.server.models import InitializationOptions
from mcp.types import ServerCapabilities

init_options = InitializationOptions(
    server_name="ISAC-server-mcp",
    server_version="1.0.0",
    capabilities=ServerCapabilities(tools={})
)

async def main(transport="stdio", port=8001):
    
    if transport == "stdio":
        from mcp.server.stdio import stdio_server
        async with stdio_server() as (read_stream, write_stream):
            await server.run(read_stream, write_stream, init_options)
    elif transport == "http":
        from mcp.server.sse import SseServerTransport
        from starlette.applications import Starlette
        from starlette.routing import Route, Mount
        from starlette.responses import Response
        import uvicorn
        
        sse = SseServerTransport("/messages")
        
        async def handle_sse(request):
            try:
                async with sse.connect_sse(
                    request.scope, request.receive, request._send
                ) as streams:
                    await server.run(streams[0], streams[1], init_options)
            except Exception as e:
                print(f"SSE handler error: {e}")
            return Response()
        
        routes = [
            Route("/mcp/ISAC/sse", endpoint=handle_sse, methods=["GET"]),
            Mount("/mcp/ISAC/messages", app=sse.handle_post_message),
        ]
        
        app = Starlette(routes=routes)
        config = uvicorn.Config(app, host="127.0.0.1", port=port, log_level="error")
        uvicorn_server = uvicorn.Server(config)
        await uvicorn_server.serve()

if __name__ == "__main__":
    import sys
    import logging
    import argparse
    
    parser = argparse.ArgumentParser(description="ISAC Server MCP")
    parser.add_argument("--transport", choices=["stdio", "http"], default="stdio", help="Transport method")
    parser.add_argument("--port", type=int, default=8001, help="HTTP port (only for http transport)")
    args = parser.parse_args()
    
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
        stream=sys.stderr
    )
    
    logger = logging.getLogger(__name__)
    logger.info(f"Start the ISAC Server MCP ({args.transport})...")
    logger.info(f"PF API address: {PF_API_URL}")
    if args.transport == "http":
        logger.info(f"HTTP server port: {args.port}")
    logger.info("Please make sure the Solugen PF service is loaded.")
    
    asyncio.run(main(args.transport, args.port))