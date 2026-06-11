#!/usr/bin/env python3
"""
OA Server - MCP Server with query_mum & ppt_generate
"""

import asyncio
import aiohttp
import json
import os
import subprocess
import sys
from pathlib import Path
from typing import List, Dict, Any
from mcp.server import Server
from mcp.types import Tool, TextContent

# MCP server
server = Server("OA-server-mcp")

# Chat history for MUM agent
mum_chat_history = []

# config
from config import PF_API_CONFIG
PF_API_URL = f"{PF_API_CONFIG['base_url']}{PF_API_CONFIG['chat_endpoint']}"

# PPT agent directory
PPT_AGENT_DIR = Path(__file__).parent / "ppt_agent"
MD2PPT_SCRIPT = PPT_AGENT_DIR / "mcp_md2ppt.py"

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

def get_ppt_templates():
    """Get available PPT templates from ppt_agent directory"""
    templates = []
    if PPT_AGENT_DIR.exists():
        for file in PPT_AGENT_DIR.glob("*.pptx"):
            templates.append(file.name)
    return templates

async def parse_and_generate_ppt(user_input):
    """Parse user input and generate PPT"""
    try:
        # Get available templates
        templates = get_ppt_templates()
        if not templates:
            return f"Error: No PPT templates found in {PPT_AGENT_DIR}"
        
        # If no input, show templates
        if not user_input or user_input.strip() == "":
            template_list = "\n".join([f"{i}. {template}" for i, template in enumerate(templates, 1)])
            return f"PPT Generator\n\nAvailable templates:\n{template_list}\n\nUsage: Enter 'file_path,template_number'\nExample: C:\\Users\\user\\file.md,1"
        
        # Try to parse input as "path,number"
        if ',' in user_input:
            parts = user_input.split(',', 1)
            md_path = parts[0].strip()
            try:
                template_choice = int(parts[1].strip())
            except ValueError:
                return f"Invalid template number. Please use format: file_path,template_number\nExample: C:\\Users\\user\\file.md,1"
        else:
            # Treat as file path only, show templates
            md_path = user_input.strip()
            md_file = Path(md_path)
            if md_file.exists() and md_file.suffix.lower() == '.md':
                template_list = "\n".join([f"{i}. {template}" for i, template in enumerate(templates, 1)])
                return f"File found: {md_path}\n\nAvailable templates:\n{template_list}\n\nNext: Enter '{md_path},template_number'\nExample: {md_path},1"
            else:
                return f"Please enter a valid markdown file path.\nFormat: file_path,template_number\nExample: C:\\Users\\user\\file.md,1"
        
        # Validate file
        md_file = Path(md_path)
        if not md_file.exists():
            return f"File not found: {md_path}\nPlease check the path and try again."
        
        if not md_file.suffix.lower() == '.md':
            return f"Not a markdown file: {md_path}\nPlease provide a .md file."
        
        # Validate template choice
        if not (1 <= template_choice <= len(templates)):
            return f"Invalid template choice: {template_choice}\nPlease select 1-{len(templates)}"
        
        selected_template = templates[template_choice - 1]
        template_path = PPT_AGENT_DIR / selected_template
        output_path = md_file.parent / f"{md_file.stem}.pptx"
        
        # Generate PPT - direct function call instead of subprocess
        try:
            # Import and call the function directly
            import sys
            sys.path.insert(0, str(PPT_AGENT_DIR))
            from mcp_md2ppt import markdown_to_ppt
            
            # Call the function directly
            markdown_to_ppt(str(md_file), str(template_path), str(output_path))
            
            if output_path.exists():
                return f"✅ PPT generated successfully!\n\n📁 Files:\n- Source: {md_file}\n- Template: {selected_template}\n- Output: {output_path}"
            else:
                return f"⚠️ PPT generation completed but output file not found\n\n📁 Expected: {output_path}"
                
        except Exception as ppt_error:
            return f"❌ PPT generation failed\n\n📁 Files:\n- Source: {md_file}\n- Template: {selected_template}\n- Output: {output_path}\n\n🚫 Error:\n{str(ppt_error)}"
            
    except Exception as e:
        import traceback
        return f"Error: {str(e)}\n\nTraceback:\n{traceback.format_exc()}"

@server.list_tools()
async def list_tools():
    return [
        Tool(
            name="query_mum",
            description="Query MUM agent for MUM-related questions",
            inputSchema={
                "type": "object",
                "properties": {
                    "question": {"type": "string", "description": "the question for MUM agent"}
                }
            }
        ),
        Tool(
            name="ppt_generate",
            description="Generate PPT from Markdown files using templates. Input format: 'md_path,template_choice' or just call without input to see templates.",
            inputSchema={
                "type": "object",
                "properties": {
                    "input": {"type": "string", "description": "User input: either empty to see templates, or 'file_path,template_number'"}
                },
                "required": []
            }
        )
    ]

@server.call_tool()
async def call_tool(name, arguments):
    global mum_chat_history
    
    try:
        if name == "query_mum":
            question = arguments["question"]
            answer = await call_pf_api(question, "mum", mum_chat_history)
            
            mum_chat_history.append({"type": "human", "human": question, "ai": ""})
            mum_chat_history.append({"type": "ai", "human": "", "ai": answer})
            
            return [TextContent(type="text", text=answer)]
            
        elif name == "ppt_generate":
            user_input = arguments.get("input", "")
            result = await parse_and_generate_ppt(user_input)
            return [TextContent(type="text", text=result)]
            
    except Exception as e:
        return [TextContent(type="text", text=f"Error: {str(e)}")]

# Export init options for unified server
from mcp.server.models import InitializationOptions
from mcp.types import ServerCapabilities

init_options = InitializationOptions(
    server_name="OA-server-mcp",
    server_version="1.0.0",
    capabilities=ServerCapabilities(tools={})
)

async def main(transport="stdio", port=8002):
    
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
            Route("/mcp/OA/sse", endpoint=handle_sse, methods=["GET"]),
            Mount("/mcp/OA/messages", app=sse.handle_post_message),
        ]
        
        app = Starlette(routes=routes)
        config = uvicorn.Config(app, host="127.0.0.1", port=port, log_level="error")
        uvicorn_server = uvicorn.Server(config)
        await uvicorn_server.serve()

if __name__ == "__main__":
    import logging
    import argparse
    
    parser = argparse.ArgumentParser(description="OA Server MCP")
    parser.add_argument("--transport", choices=["stdio", "http"], default="stdio", help="Transport method")
    parser.add_argument("--port", type=int, default=8002, help="HTTP port (only for http transport)")
    args = parser.parse_args()
    
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
        stream=sys.stderr
    )
    
    logger = logging.getLogger(__name__)
    logger.info(f"Start the OA Server MCP ({args.transport})...")
    logger.info(f"PF API address: {PF_API_URL}")
    if args.transport == "http":
        logger.info(f"HTTP server port: {args.port}")
    logger.info("Please make sure the Solugen PF service is loaded.")
    
    asyncio.run(main(args.transport, args.port))