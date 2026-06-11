import json
import os
import shutil
import sys

skip_knowledge = '-nk' in sys.argv or '--no-knowledge' in sys.argv

script_dir = os.path.dirname(os.path.abspath(__file__))

# Load coder-specific prompt
template_file = os.path.abspath(os.path.join(script_dir, '../prompt/template_prompt_coder.py'))
template_globals = {}
with open(template_file, 'r', encoding='utf-8') as f:
    exec(f.read(), template_globals)
combined_prompt = template_globals['combined_prompt']

agent_name = "mcg-coder"
agent_file = os.path.expanduser(f"~/.kiro/agents/{agent_name}.json")
context_dir = os.path.expanduser(f"~/.kiro/agents/{agent_name}_context")
knowledge_dir = os.path.expanduser(f"~/.kiro/knowledge_bases/{agent_name}")

# Shared context/knowledge from mcg
mcg_context_src = os.path.abspath(os.path.join(script_dir, '../context/kiro_cli_format_md'))
mcg_knowledge_src = os.path.abspath(os.path.join(script_dir, '../knowledge/kiro_cli_format_json'))

for path in [agent_file, context_dir, knowledge_dir]:
    if os.path.exists(path):
        (os.remove if os.path.isfile(path) else shutil.rmtree)(path)
        print(f"✅ Removed: {path}")

print("="*60)
print("STEP-1: Copy shared context files from mcg")
print("="*60)

if not os.path.exists(mcg_context_src):
    print(f"❌ MCG context not found: {mcg_context_src}")
    print("   Run deploy.sh (mcg-agent) first to generate context files")
    exit(1)

os.makedirs(context_dir, exist_ok=True)
md_files = [f for f in os.listdir(mcg_context_src) if f.endswith('.md')]
for f in md_files:
    shutil.copy2(os.path.join(mcg_context_src, f), os.path.join(context_dir, f))
print(f"✅ Copied {len(md_files)} context files")

resources = [f"file://{os.path.join(context_dir, f)}" for f in sorted(md_files)]

print("="*60)
print("STEP-2: Copy shared knowledge files from mcg")
print("="*60)

if not skip_knowledge and os.path.exists(mcg_knowledge_src):
    os.makedirs(knowledge_dir, exist_ok=True)
    json_files = [f for f in os.listdir(mcg_knowledge_src) if f.endswith('.json')]
    for f in json_files:
        shutil.copy2(os.path.join(mcg_knowledge_src, f), os.path.join(knowledge_dir, f))
    print(f"✅ Copied {len(json_files)} knowledge files")
else:
    print("ℹ️  Skipping knowledge files")

print("="*60)
print("STEP-3: Deploy agent config")
print("="*60)

agent_config = {
    "name": agent_name,
    "description": "Moshell Coder - outputs only executable Moshell code, no explanations",
    "prompt": combined_prompt,
    "mcpServers": {},
    "tools": ["*"],
    "toolAliases": {},
    "allowedTools": ["read", "shell", "knowledge"],
    "resources": resources,
    "hooks": {},
    "toolsSettings": {},
    "useLegacyMcpJson": True,
    "model": "claude-sonnet-4.6"
}

os.makedirs(os.path.dirname(agent_file), exist_ok=True)
with open(agent_file, 'w', encoding='utf-8') as f:
    json.dump(agent_config, f, indent=2, ensure_ascii=False)
print(f"✅ Deployed: {agent_file}")

backup = os.path.join(script_dir, "mcg-coder.json")
with open(backup, 'w', encoding='utf-8') as f:
    json.dump(agent_config, f, indent=2, ensure_ascii=False)
print(f"✅ Backup: {backup}")
