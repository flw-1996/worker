
# How to install fast-agent in lab? (different with official site)

	python3 -m venv .mcp
	source .mcp/bin/activate
	pip install fast-agent-mcp  --proxy http://10.163.193.8:8080

# Launch MCP server

	python agent_one.py  --server --port 8001


# Launch MCP host(client)

	python agent_two.py
