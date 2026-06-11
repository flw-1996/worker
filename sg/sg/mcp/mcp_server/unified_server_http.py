#!/usr/bin/env python3
"""
Unified HTTP MCP Server - Hosts DocsQuery, ISAC, and OA MCP agents
"""

import asyncio
import sys
import logging
import argparse
from starlette.applications import Starlette
from starlette.routing import Route, Mount
from starlette.responses import Response
import uvicorn

# Import MCP servers
from DocsQuery_server import server as docsquery_server, init_options as docsquery_init_options
from ISAC_server import server as isac_server, init_options as isac_init_options
from OA_server import server as oa_server, init_options as oa_init_options
from mcp.server.sse import SseServerTransport

async def create_unified_server(port=8000):
    """Create unified server with multiple MCP agents"""
    
    # Create SSE transports for each agent
    docsquery_sse = SseServerTransport("/mcp/DocsQuery/messages")
    isac_sse = SseServerTransport("/mcp/ISAC/messages")
    oa_sse = SseServerTransport("/mcp/OA/messages")
    
    # DocsQuery agent handler
    async def handle_docsquery_sse(request):
        try:
            async with docsquery_sse.connect_sse(
                request.scope, request.receive, request._send
            ) as streams:
                await docsquery_server.run(streams[0], streams[1], docsquery_init_options)
        except Exception as e:
            print(f"DocsQuery SSE handler error: {e}")
        return Response()
    
    # ISAC agent handler  
    async def handle_isac_sse(request):
        try:
            async with isac_sse.connect_sse(
                request.scope, request.receive, request._send
            ) as streams:
                await isac_server.run(streams[0], streams[1], isac_init_options)
        except Exception as e:
            print(f"ISAC SSE handler error: {e}")
        return Response()
    
    # OA agent handler
    async def handle_oa_sse(request):
        try:
            async with oa_sse.connect_sse(
                request.scope, request.receive, request._send
            ) as streams:
                await oa_server.run(streams[0], streams[1], oa_init_options)
        except Exception as e:
            print(f"OA SSE handler error: {e}")
        return Response()
    
    # Define routes
    routes = [
        Route("/mcp/DocsQuery/sse", endpoint=handle_docsquery_sse, methods=["GET"]),
        Mount("/mcp/DocsQuery/messages", app=docsquery_sse.handle_post_message),
        Route("/mcp/ISAC/sse", endpoint=handle_isac_sse, methods=["GET"]),
        Mount("/mcp/ISAC/messages", app=isac_sse.handle_post_message),
        Route("/mcp/OA/sse", endpoint=handle_oa_sse, methods=["GET"]),
        Mount("/mcp/OA/messages", app=oa_sse.handle_post_message),
    ]
    
    app = Starlette(routes=routes)
    config = uvicorn.Config(app, host="127.0.0.1", port=port, log_level="error")
    uvicorn_server = uvicorn.Server(config)
    await uvicorn_server.serve()

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Unified HTTP MCP Server")
    parser.add_argument("--port", type=int, default=8000, help="HTTP port")
    args = parser.parse_args()
    
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
        stream=sys.stderr
    )
    
    logger = logging.getLogger(__name__)
    logger.info(f"Starting Unified HTTP MCP Server on port {args.port}...")
    logger.info("Available endpoints:")
    logger.info("  - DocsQuery Agent: /mcp/DocsQuery/sse")
    logger.info("  - ISAC Agent: /mcp/ISAC/sse")
    logger.info("  - OA Agent: /mcp/OA/sse")
    
    asyncio.run(create_unified_server(args.port))