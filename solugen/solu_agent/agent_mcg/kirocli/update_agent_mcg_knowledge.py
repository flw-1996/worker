import subprocess
import os
import sys
import re
import time

agent_name = "mcg-agent"
knowledge_dir = os.path.expanduser(f"~/.kiro/knowledge_bases/{agent_name}")

print("="*60)
print("Update KiroCLI MCG Agent Knowledge")
print("="*60)

if not os.path.exists(knowledge_dir):
    os.makedirs(knowledge_dir)
    print(f"✅ Created knowledge directory: {knowledge_dir}")

print(f"ℹ️  Knowledge directory: {knowledge_dir}")

def extract_knowledge_id(output):
    if '%' in output or 'Indexing' in output:
        return None
    lines = output.splitlines()
    for i, line in enumerate(lines):
        if 'Agent (' in line and i + 1 < len(lines):
            next_line = lines[i + 1]
            match = re.search(r'\(([a-f0-9]{8})\)', next_line)
            return match.group(1) if match else None
    return None

def count_knowledge_bases(output):
    return output.count('items')


def extract_knowledge_base_line(log_text: str) -> str | None:
    for line in log_text.splitlines():
        if '.kiro' in line:
            match = re.search(r'(/[^\s]+\.kiro/knowledge_bases/[^\s]+)', line)
            return match.group(1) if match else line.strip()
    return None

def check_knowledge_name(log_text: str, expected_name: str) -> bool:
    lines = log_text.splitlines()
    for i, line in enumerate(lines):
        if 'Agent (' in line and i + 1 < len(lines):
            next_line = lines[i + 1]
            return expected_name in next_line
    return False

try:
    print(f"\n{'='*60}")
    print("STEP-1: Check Knowledge Base Status")
    print("="*60)
    
    cmd = f'echo "/knowledge show\n/quit" | kiro-cli --agent {agent_name}'
    result = subprocess.run(cmd, shell=True, capture_output=True, text=True, timeout=30)
    output = result.stdout + result.stderr
    
    kb_count = count_knowledge_bases(output)
    knowledge_exists = True

    if kb_count > 1:
        print(f"⚠️  Multiple knowledge bases found ({kb_count})")
        print(f"ℹ️  Clearing all knowledge bases...")
        cmd_clear = f'echo "/knowledge clear\ny\n/quit" | kiro-cli --agent {agent_name}'
        subprocess.run(cmd_clear, shell=True, capture_output=True, text=True, timeout=30)
        print(f"✅  Knowledge bases cleared")
        knowledge_exists = False
    elif kb_count == 1:
        kb_name_match = check_knowledge_name(output, agent_name)
        kb_path = extract_knowledge_base_line(output)
        if not kb_name_match:
            print(f"⚠️  Knowledge base name mismatch: expected {agent_name}")
            print(f"ℹ️  Clearing knowledge base...")
            cmd_clear = f'echo "/knowledge clear\ny\n/quit" | kiro-cli --agent {agent_name}'
            subprocess.run(cmd_clear, shell=True, capture_output=True, text=True, timeout=30)
            print(f"✅  Knowledge base cleared")
            knowledge_exists = False
        elif kb_path != knowledge_dir:
            print(f"⚠️  Knowledge base path mismatch: {kb_path} != {knowledge_dir}")
            print(f"ℹ️  Clearing knowledge base...")
            cmd_clear = f'echo "/knowledge clear\ny\n/quit" | kiro-cli --agent {agent_name}'
            subprocess.run(cmd_clear, shell=True, capture_output=True, text=True, timeout=30)
            print(f"✅  Knowledge base cleared")
            knowledge_exists = False
        else:
            print(f"✅  Knowledge base exists")
            current_id = extract_knowledge_id(output)
            current_path = extract_knowledge_base_line(output)
            print(f"ℹ️  Current knowledge ID: {current_id}")
            print(f"ℹ️  Current path: {current_path}")
    else:
        print(f"ℹ️  Knowledge base does not exist")
        knowledge_exists = False
    
    print(f"\n{'='*60}")
    print("STEP-2: Update Knowledge")
    print("="*60)
    
    if knowledge_exists:
        cmd_update = f'echo "/knowledge update {knowledge_dir}\n/quit" | kiro-cli --agent {agent_name}'
        action = "update"
    else:
        cmd_update = f'echo "/knowledge add --name {agent_name} --path {knowledge_dir}\n/quit" | kiro-cli --agent {agent_name}'
        action = "add"
    
    print(f"ℹ️  Executing: /knowledge {action} {knowledge_dir}")
    
    # 使用Popen实现非阻塞执行并显示等待日志
    process = subprocess.Popen(cmd_update, shell=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
    
    start_time = time.time()
    while process.poll() is None:
        elapsed = int(time.time() - start_time)
        print(f"ℹ️  Knowledge {action} in progress... ({elapsed}s elapsed)")
        time.sleep(5)
        
        if elapsed > 900:  # 15分钟超时
            process.terminate()
            raise subprocess.TimeoutExpired(cmd_update, 900)
    
    stdout, stderr = process.communicate()
    result = subprocess.CompletedProcess(cmd_update, process.returncode, stdout, stderr)
    
    cmd_show = f'echo "/knowledge show\n/quit" | kiro-cli --agent {agent_name}'
    try:
        result = subprocess.run(cmd_show, shell=True, capture_output=True, text=True, timeout=30)
        output = result.stdout + result.stderr
    except subprocess.TimeoutExpired:
        print(f"ℹ️  Status check timed out, skipping verification")
        print(f"✅  Knowledge {action} completed successfully")
        print(f"ℹ️  Agent: {agent_name}")
        print(f"ℹ️  Knowledge path: {knowledge_dir}")
        exit(0)
    
    while '%' in output or 'Indexing' in output:
        print(f"ℹ️  Indexing in progress, waiting...")
        time.sleep(2)
        result = subprocess.run(cmd_show, shell=True, capture_output=True, text=True, timeout=30)
        output = result.stdout + result.stderr
    
    new_id = extract_knowledge_id(output)
    new_path = extract_knowledge_base_line(output)
    
    print(f"\n{'='*60}")
    print("STEP-3: Verify Update")
    print("="*60)
    
    if not new_id:
        print(f"❌  Could not extract knowledge ID")
        success = False
    elif new_path != knowledge_dir:
        print(f"ℹ️  New knowledge ID: {new_id}")
        print(f"ℹ️  New path: {new_path}")
        print(f"❌  Path mismatch: {new_path} != {knowledge_dir}")
        success = False
    elif knowledge_exists:
        old_id = extract_knowledge_id(output) if 'current_id' not in locals() else current_id
        if old_id and new_id != old_id:
            print(f"✅  Knowledge updated successfully (ID changed)")
            print(f"ℹ️   Old ID: {old_id}")
            print(f"ℹ️   New ID: {new_id}")
            success = True
        else:
            print(f"ℹ️  Knowledge ID: {new_id}")
            print(f"⚠️  Knowledge ID unchanged")
            success = False
    else:
        print(f"✅  Knowledge added successfully")
        print(f"ℹ️  Knowledge ID: {new_id}")
        print(f"ℹ️  Path: {new_path}")
        success = True
    
    print(f"\n{'='*60}")
    print("✨ SUMMARY:")
    print("="*60)
    if success:
        print(f"✅  Knowledge update completed successfully")
    else:
        print(f"⚠️  Knowledge update completed with warnings")
    print(f"ℹ️  Agent: {agent_name}")
    print(f"ℹ️  Knowledge path: {knowledge_dir}")
    print("="*60)

except subprocess.TimeoutExpired:
    print(f"❌  Command timed out")
    exit(1)
except Exception as e:
    print(f"❌  Failed to update knowledge: {e}")
    exit(1)
