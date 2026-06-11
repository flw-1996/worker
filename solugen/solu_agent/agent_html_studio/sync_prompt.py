import json

with open("PROMPT.md", encoding="utf-8") as f:
    prompt = f.read()

obj = {
    "$schema": "https://raw.githubusercontent.com/aws/amazon-q-developer-cli/refs/heads/main/schemas/agent-v1.json",
    "name": "vizcraft-agent",
    "description": "VizCraft - generates any HTML visualization, chart, dashboard, diagram or presentation as a complete self-contained page.",
    "prompt": prompt,
    "mcpServers": {},
    "tools": ["*"],
    "toolAliases": {},
    "allowedTools": ["shell", "fs_write", "fs_read"],
    "resources": [],
    "hooks": {},
    "toolsSettings": {},
    "useLegacyMcpJson": True,
    "model": "claude-sonnet-4.5"
}

out = json.dumps(obj, ensure_ascii=False, indent=2)
json.loads(out)
with open("vizcraft-agent.json", "w", encoding="utf-8", newline="\n") as f:
    f.write(out)
print("OK, prompt chars:", len(prompt))
