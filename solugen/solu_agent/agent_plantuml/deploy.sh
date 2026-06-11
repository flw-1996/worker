#!/bin/bash
# 部署 plantuml-agent 到本地 kiro-cli

set -e

AGENT_NAME="plantuml-agent"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
AGENT_FILE="$SCRIPT_DIR/${AGENT_NAME}.json"
KIRO_AGENT_DIR="$HOME/.kiro/agents"
KIRO_AGENT_SUBDIR="$KIRO_AGENT_DIR/$AGENT_NAME"

cd "$SCRIPT_DIR"

command -v kiro-cli >/dev/null 2>&1 || { echo "❌ kiro-cli not found"; exit 1; }

for f in plantuml-agent.json PROMPT.md; do
    [ ! -f "$f" ] && { echo "❌ 缺少文件: $SCRIPT_DIR/$f"; exit 1; }
done

echo "🗑️  清理旧文件..."
rm -f "$KIRO_AGENT_DIR/${AGENT_NAME}.json"
rm -rf "$KIRO_AGENT_SUBDIR"

mkdir -p "$KIRO_AGENT_SUBDIR"
python3 -c "
import json, re
deploy_dir = '$KIRO_AGENT_SUBDIR'
obj = json.load(open('$AGENT_FILE', encoding='utf-8'))
obj['prompt'] = f'file://{deploy_dir}/PROMPT.md'
content = re.sub(r'[\x00-\x08\x0b\x0c\x0e-\x1f]', '', json.dumps(obj, ensure_ascii=False, indent=2))
open('$KIRO_AGENT_DIR/${AGENT_NAME}.json', 'w', encoding='utf-8').write(content)
" || { echo "❌ JSON generation failed"; exit 1; }

cp "$SCRIPT_DIR/PROMPT.md" "$KIRO_AGENT_SUBDIR/PROMPT.md"

# 部署 skills
KIRO_SKILLS_DIR="$HOME/.kiro/skills"
if [ -d "$SCRIPT_DIR/skills" ]; then
    echo "📚 部署 skills..."
    for skill_dir in "$SCRIPT_DIR/skills"/*/; do
        skill_name=$(basename "$skill_dir")
        mkdir -p "$KIRO_SKILLS_DIR/$skill_name"
        cp "$skill_dir"SKILL.md "$KIRO_SKILLS_DIR/$skill_name/SKILL.md"
        echo "   ✓ $skill_name"
    done
fi

echo "✅ ${AGENT_NAME} 部署完成"
echo ""
echo "Manual test:"
echo "  kiro-cli chat --agent $AGENT_NAME \"画一个用户登录流程图\""
