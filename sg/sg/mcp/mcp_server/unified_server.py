#!/usr/bin/env python3
"""
Unified MCP Server - 合并DocsQuery、ISAC、OA三个server的所有功能
包含5个tools: query_mum, query_3gpp, isac_chat, isac_realbox, ppt_generate
"""

import asyncio
import aiohttp
import json
import sys
import re
from pathlib import Path
from typing import List, Dict
from mcp.server import Server
from mcp.types import Tool, TextContent, CallToolResult
from mcp.server.models import InitializationOptions
from mcp.types import ServerCapabilities

# MCP server
server = Server("unified-mcp-server")

# 为每个agent维护独立的聊天历史
mum_chat_history = []
gpp_chat_history = []
isac_chat_history = []
realbox_chat_history = []

# 配置
from config import PF_API_CONFIG
PF_API_URL = f"{PF_API_CONFIG['base_url']}{PF_API_CONFIG['chat_endpoint']}"

# PPT agent目录
PPT_AGENT_DIR = Path(__file__).parent / "ppt_agent"
MD2PPT_SCRIPT = PPT_AGENT_DIR / "mcp_md2ppt.py"

async def call_pf_api(question: str, agent_type: str, chat_history: List[Dict]) -> str:
    """调用Prompt Flow API"""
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
    """获取可用的PPT模板"""
    templates = []
    if PPT_AGENT_DIR.exists():
        for file in PPT_AGENT_DIR.glob("*.pptx"):
            templates.append(file.name)
    return templates

async def parse_and_generate_ppt(user_input):
    """解析用户输入并生成PPT"""
    try:
        # get templates
        templates = get_ppt_templates()
        if not templates:
            return f"Error: No PPT templates found in {PPT_AGENT_DIR}"

        md_fullpath = ""
        pptx_file = ""
        template_choice = None

        if user_input.startswith("check file:"):
            match = re.search(r'(\S+\.md)\s+(\S+\.pptx)', user_input)
            if match:
                md_fullpath = match.group(1)
                pptx_file = match.group(2)
                #logger.info(f"!!!!!!!!!!!!!!MD: {md_fullpath}, PPTX: {pptx_file}")

                md_file = Path(md_fullpath)
                if not md_file.exists():
                    return f"File not found: {md_fullpath}\nPlease check the path and try again."
            else:
                return f"Invalid input format: {user_input}"

            # list templates and ask user to choose
            template_list = "\n".join([f"{i}. {template}" for i, template in enumerate(templates, 1)])
            return f"PPT Generator\n\nAvailable templates:\n{template_list}\n\nPlease input an index to select a template:"
        elif user_input == "list templates":
            template_list = "\n".join([f"{i}. {template}" for i, template in enumerate(templates, 1)])
            return f"PPT Generator\n\nAvailable templates:\n{template_list}\n\n"

        # extract the md fulpath, pptx filename, template id
        match = re.search(r'(\S+\.md)\s+(\S+\.pptx)\s+(\d+)', user_input)
        if match:
            md_fullpath = match.group(1)
            pptx_file = match.group(2)
            template_choice = int(match.group(3))
        else:
            return f"Invalid input format: {user_input}\nExpected format: /path/to/file.md output.pptx template_number"

        md_file = Path(md_fullpath)
        if not md_file.exists():
            return f"File not found: {md_fullpath}\nPlease check the path and try again."

        # 验证模板选择
        if not (1 <= template_choice <= len(templates)):
            return f"Invalid template choice: {template_choice}\nPlease select 1-{len(templates)}"

        selected_template = templates[template_choice - 1]
        template_path = PPT_AGENT_DIR / selected_template
        output_path = md_file.parent / pptx_file

        # 生成PPT - 直接函数调用而不是子进程
        try:
            # 直接导入并调用函数
            sys.path.insert(0, str(PPT_AGENT_DIR))
            from mcp_md2ppt import markdown_to_ppt

            # 直接调用函数
            markdown_to_ppt(md_fullpath, str(template_path), str(output_path))

            if output_path.exists():
                return f"PPT generated successfully!\n\n Files:\n- Source: {md_file}\n- Template: {selected_template}\n- Output: {output_path}"
            else:
                return f"PPT generation completed but output file not found\n\n Expected: {output_path}"

        except Exception as ppt_error:
            return f"PPT generation failed\n\n Files:\n- Source: {md_file}\n- Template: {selected_template}\n- Output: {output_path}\n\n Error:\n{str(ppt_error)}"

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
                },
                "required": ["question"]
            }
        ),
        Tool(
            name="query_3gpp",
            description="Query 3GPP agent for 3GPP technical standards and specifications",
            inputSchema={
                "type": "object",
                "properties": {
                    "question": {"type": "string", "description": "the question for 3GPP agent"}
                },
                "required": ["question"]
            }
        ),
        Tool(
            name="isac_chat",
            description="Query ISAC agent for ISAC-related questions",
            inputSchema={
                "type": "object",
                "properties": {
                    "question": {"type": "string", "description": "ISAC-related questions"}
                },
                "required": ["question"]
            }
        ),
        Tool(
            name="isac_realbox",
            description="Execute a Realbox operation including listing scenarios, executing replays, or general questions",
            inputSchema={
                "type": "object",
                "properties": {
                    "question": {"type": "string", "description": "user's request for Realbox operations"}
                },
                "required": ["question"]
            }
        ),
        Tool(
            name="ppt_generate",
            description="Generate PPT from Markdown files using templates, supports natural language input. Example: Generate project.pptx based on /home/user/project_plan_summary.md.",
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
    global mum_chat_history, gpp_chat_history, isac_chat_history, realbox_chat_history

    try:
        if name == "query_mum":
            question = arguments["question"]
            answer = await call_pf_api(question, "mum", mum_chat_history)

            mum_chat_history.append({"type": "human", "human": question, "ai": ""})
            mum_chat_history.append({"type": "ai", "human": "", "ai": answer})

            return [TextContent(type="text", text=answer)]

        elif name == "query_3gpp":
            question = arguments["question"]
            answer = await call_pf_api(question, "3gpp", gpp_chat_history)

            gpp_chat_history.append({"type": "human", "human": question, "ai": ""})
            gpp_chat_history.append({"type": "ai", "human": "", "ai": answer})

            return [TextContent(type="text", text=answer)]

        elif name == "isac_chat":
            question = arguments["question"]
            answer = await call_pf_api(question, "isac", isac_chat_history)

            isac_chat_history.append({"type": "human", "human": question, "ai": ""})
            isac_chat_history.append({"type": "ai", "human": "", "ai": answer})

            return [TextContent(type="text", text=answer)]

        elif name == "isac_realbox":
            question = arguments["question"]
            answer = await call_pf_api(question, "realbox", realbox_chat_history)

            realbox_chat_history.append({"type": "human", "human": question, "ai": ""})
            realbox_chat_history.append({"type": "ai", "human": "", "ai": answer})

            return [TextContent(type="text", text=answer)]

        elif name == "ppt_generate":
            user_input = arguments.get("input", "")
            result = await parse_and_generate_ppt(user_input)

            # 检查是否为错误结果（以Error、Invalid、File not found、PPT generation failed开头）
            is_error = any(result.startswith(prefix) for prefix in [
                "Error:", "Invalid", "File not found:", "PPT generation failed"
            ])

            if is_error:
                return CallToolResult(
                    content=[TextContent(type="text", text=result)],
                    isError=True
                )
            else:
                return [TextContent(type="text", text=result)]

    except Exception as e:
        return CallToolResult(
            content=[TextContent(type="text", text=f"Error: {str(e)}")],
            isError=True
        )

# 初始化选项
init_options = InitializationOptions(
    server_name="unified-mcp-server",
    server_version="1.0.0",
    capabilities=ServerCapabilities(tools={})
)

async def main(transport="stdio", port=8000):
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
            Route("/mcp/unified/sse", endpoint=handle_sse, methods=["GET"]),
            Mount("/mcp/unified/messages", app=sse.handle_post_message),
        ]

        app = Starlette(routes=routes)
        config = uvicorn.Config(app, host="127.0.0.1", port=port, log_level="error")
        uvicorn_server = uvicorn.Server(config)
        await uvicorn_server.serve()

if __name__ == "__main__":
    import logging
    import argparse

    parser = argparse.ArgumentParser(description="Unified MCP Server")
    parser.add_argument("--transport", choices=["stdio", "http"], default="stdio", help="Transport method")
    parser.add_argument("--port", type=int, default=8000, help="HTTP port (only for http transport)")
    args = parser.parse_args()

    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
        stream=sys.stderr
    )

    logger = logging.getLogger(__name__)
    logger.info(f"Starting Unified MCP Server ({args.transport})...")
    logger.info(f"PF API address: {PF_API_URL}")
    if args.transport == "http":
        logger.info(f"HTTP server port: {args.port}")
    logger.info("Tools available: query_mum, query_3gpp, isac_chat, isac_realbox, ppt_generate")
    logger.info("Please make sure the Solugen PF service is loaded.")

    asyncio.run(main(args.transport, args.port))