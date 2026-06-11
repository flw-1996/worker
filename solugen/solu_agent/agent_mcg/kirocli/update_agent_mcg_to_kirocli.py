import json
import os
import shutil
import sys
import subprocess

skip_knowledge = '-nk' in sys.argv or '--no-knowledge' in sys.argv

parent_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
sys.path.insert(0, parent_dir)

template_file = os.path.abspath(os.path.join(os.path.dirname(__file__), '../prompt/template_prompt.py'))
template_globals = {}
with open(template_file, 'r', encoding='utf-8') as f:
    exec(f.read(), template_globals)
combined_prompt = template_globals['combined_prompt']

agent_name = "mcg-agent"
agent_file = os.path.expanduser(f"~/.kiro/agents/{agent_name}.json")
context_dir = os.path.expanduser(f"~/.kiro/agents/{agent_name}_context")
knowledge_dir = os.path.expanduser(f"~/.kiro/knowledge_bases/{agent_name}")
context_kirocli_format_dir_md = "../context/kiro_cli_format_md"
knowledge_kirocli_format_dir_json = "../knowledge/kiro_cli_format_json"

if os.path.exists(agent_file):
    try:
        os.remove(agent_file)
        print(f"✅ Deleted existing agent file: {agent_file}")
    except Exception as e:
        print(f"❌ Failed to delete agent file: {e}")

if os.path.exists(context_dir):
    try:
        shutil.rmtree(context_dir)
        print(f"✅ Deleted existing context directory: {context_dir}")
    except Exception as e:
        print(f"❌ Failed to delete context directory: {e}")

if os.path.exists(knowledge_dir):
    try:
        shutil.rmtree(knowledge_dir)
        print(f"✅ Deleted existing knowledge directory: {knowledge_dir}")
    except Exception as e:
        print(f"❌ Failed to delete knowledge directory: {e}")

print("="*60)
print(f"STEP-1: Generate {agent_name}.json")
print("="*60)

print(f"ℹ️  Loading combined prompt from template_prompt.py...")
try:
    prompt = combined_prompt
    print(f"✅ Loaded combined_prompt (general_qa + generate_code)")
    print(f"ℹ️  Prompt length: {len(prompt)} characters")
except Exception as e:
    print(f"❌ Failed to load prompt: {e}")
    exit(1)

resources = []
if os.path.exists(context_kirocli_format_dir_md):
    md_files = [f for f in os.listdir(context_kirocli_format_dir_md) if f.endswith('.md')]
    print(f"ℹ️  Found {len(md_files)} Markdown files in {context_kirocli_format_dir_md}")
    
    for md_file in sorted(md_files):
        resource_name = md_file.replace('.md', '')
        file_path = os.path.abspath(os.path.join(context_kirocli_format_dir_md, md_file))
        resources.append({
            "name": resource_name,
            "path": file_path
        })
        print(f"✅ Added resource: {resource_name}")
else:
    print(f"❌ Source directory not found: {context_kirocli_format_dir_md}")
    print(f"ℹ️  Run convert_templates_to_kirocli_format.py first")
    exit(1)

agent_config = {
    "name": agent_name,
    "description": "You are a moshell agent, help me to check my knowledge database and generate moshell script/code",
    "prompt": prompt,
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

print(f"✅ Generated agent configuration")
print(f"ℹ️  Agent name: {agent_config['name']}")
print(f"ℹ️  Description: {agent_config['description']}")
print(f"ℹ️  Resources count: {len(resources)}")

print(f"\n{'='*60}")
print("STEP-2: Copy Context Files")
print("="*60)

try:
    os.makedirs(context_dir, exist_ok=True)
    print(f"✅ Created context directory: {context_dir}")
except Exception as e:
    print(f"❌ Failed to create context directory: {e}")
    exit(1)

md_files = [f for f in os.listdir(context_kirocli_format_dir_md) if f.endswith('.md')]
for md_file in md_files:
    src = os.path.join(context_kirocli_format_dir_md, md_file)
    dst = os.path.join(context_dir, md_file)
    shutil.copy2(src, dst)
    print(f"✅ Copied {md_file}")

print(f"✅ Copied {len(md_files)} files to {context_dir}")

print(f"\n{'='*60}")
print("STEP-3: Update Resources with Deployed Paths")
print("="*60)

resources = []
for md_file in sorted(md_files):
    file_path = os.path.join(context_dir, md_file)
    resources.append(f"file://{file_path}")
    resource_name = md_file.replace('.md', '')
    print(f"✅ Updated resource: {resource_name} -> file://{file_path}")

agent_config["resources"] = resources
print(f"ℹ️  Total resources: {len(resources)}")

print(f"\n{'='*60}")
print("STEP-4: Copy Knowledge Files")
print("="*60)

if skip_knowledge:
    print(f"ℹ️  Skipping knowledge files copy (--no-knowledge flag set)")
else:
    knowledge_kirocli_format_dir_json_abs = os.path.abspath(knowledge_kirocli_format_dir_json)
    print(f"ℹ️  Looking for knowledge files in: {knowledge_kirocli_format_dir_json_abs}")

    if os.path.exists(knowledge_kirocli_format_dir_json_abs):
        try:
            os.makedirs(knowledge_dir, exist_ok=True)
            print(f"✅ Created knowledge directory: {knowledge_dir}")
        except Exception as e:
            print(f"❌ Failed to create knowledge directory: {e}")
            exit(1)
        
        knowledge_json_files = [f for f in os.listdir(knowledge_kirocli_format_dir_json_abs) if f.endswith('.json')]
        for json_file in knowledge_json_files:
            src = os.path.join(knowledge_kirocli_format_dir_json_abs, json_file)
            dst = os.path.join(knowledge_dir, json_file)
            shutil.copy2(src, dst)
            print(f"✅ Copied {json_file}")
        
        print(f"✅ Copied {len(knowledge_json_files)} knowledge files to {knowledge_dir}")
    else:
        print(f"❌ Knowledge directory not found: {knowledge_kirocli_format_dir_json_abs}")
        print(f"ℹ️  Skipping knowledge files copy")

print(f"\n{'='*60}")
print("STEP-5: Deploy Agent Configuration")
print("="*60)

# Create agent directory
try:
    os.makedirs(os.path.dirname(agent_file), exist_ok=True)
    print(f"✅ Directory created/verified: {os.path.dirname(agent_file)}")
except Exception as e:
    print(f"❌ Failed to create directory: {e}")
    exit(1)

try:
    with open(agent_file, 'w', encoding='utf-8') as f:
        json.dump(agent_config, f, indent=2, ensure_ascii=False)
    
    file_size = os.path.getsize(agent_file)
    print(f"✅ Deployed agent to {agent_file}")
    print(f"ℹ️  Agent name: {agent_config['name']}")
    print(f"ℹ️  Description: {agent_config['description']}")
    print(f"ℹ️  Prompt length: {len(agent_config['prompt'])} characters")
    print(f"ℹ️  Resources count: {len(resources)}")
    print(f"ℹ️  File size: {file_size} bytes")
    
    backup_file = f"{agent_name}.json"
    with open(backup_file, 'w', encoding='utf-8') as f:
        json.dump(agent_config, f, indent=2, ensure_ascii=False)
    print(f"✅ Backup saved to {os.path.abspath(backup_file)}")
except Exception as e:
    print(f"❌ Failed to write agent file: {e}")
    exit(1)


