import subprocess
import os
import re
import time

agent_name = "mcg-coder"
knowledge_dir = os.path.expanduser(f"~/.kiro/knowledge_bases/{agent_name}")

print("="*60)
print(f"Update KiroCLI {agent_name} Knowledge")
print("="*60)

os.makedirs(knowledge_dir, exist_ok=True)

def count_knowledge_bases(output):
    return output.count('items')

def check_knowledge_name(log_text, expected_name):
    lines = log_text.splitlines()
    for i, line in enumerate(lines):
        if 'Agent (' in line and i + 1 < len(lines):
            return expected_name in lines[i + 1]
    return False

try:
    cmd = f'echo "/knowledge show\n/quit" | kiro-cli --agent {agent_name}'
    result = subprocess.run(cmd, shell=True, capture_output=True, text=True, timeout=30)
    output = result.stdout + result.stderr

    kb_count = count_knowledge_bases(output)
    knowledge_exists = kb_count == 1 and check_knowledge_name(output, agent_name)

    if kb_count > 1 or (kb_count == 1 and not knowledge_exists):
        subprocess.run(f'echo "/knowledge clear\ny\n/quit" | kiro-cli --agent {agent_name}',
                       shell=True, capture_output=True, text=True, timeout=30)
        knowledge_exists = False
        print("✅ Cleared existing knowledge")

    if knowledge_exists:
        cmd_update = f'echo "/knowledge update {knowledge_dir}\n/quit" | kiro-cli --agent {agent_name}'
        action = "update"
    else:
        cmd_update = f'echo "/knowledge add --name {agent_name} --path {knowledge_dir}\n/quit" | kiro-cli --agent {agent_name}'
        action = "add"

    print(f"ℹ️  Executing: /knowledge {action} {knowledge_dir}")
    process = subprocess.Popen(cmd_update, shell=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
    start_time = time.time()
    while process.poll() is None:
        print(f"ℹ️  Knowledge {action} in progress... ({int(time.time() - start_time)}s)")
        time.sleep(5)
        if time.time() - start_time > 900:
            process.terminate()
            raise subprocess.TimeoutExpired(cmd_update, 900)
    process.communicate()

    print(f"✅ Knowledge {action} completed")
    print(f"ℹ️  Agent: {agent_name}")
    print(f"ℹ️  Path: {knowledge_dir}")

except subprocess.TimeoutExpired:
    print("❌ Command timed out")
    exit(1)
except Exception as e:
    print(f"❌ Failed: {e}")
    exit(1)
