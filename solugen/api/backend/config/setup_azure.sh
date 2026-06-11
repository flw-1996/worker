#!/bin/bash
# 创建或更新 Azure SSO 配置

ENV_FILE="$(dirname "$0")/.env"

if [ -f "$ENV_FILE" ]; then
    echo "⚠️  $ENV_FILE 已存在，内容如下："
    cat "$ENV_FILE"
    echo
    read -p "是否覆盖？(y/N): " confirm
    if [ "$confirm" != "y" ] && [ "$confirm" != "Y" ]; then
        echo "已取消"
        exit 0
    fi
fi

echo "=== 创建 Azure SSO 配置 ==="

read -p "AZURE_CLIENT_ID: " AZURE_CLIENT_ID
read -p "AZURE_TENANT_ID: " AZURE_TENANT_ID
read -sp "AZURE_CLIENT_SECRET: " AZURE_CLIENT_SECRET
echo

cat > "$ENV_FILE" <<EOF
AZURE_CLIENT_ID=$AZURE_CLIENT_ID
AZURE_TENANT_ID=$AZURE_TENANT_ID
AZURE_CLIENT_SECRET=$AZURE_CLIENT_SECRET
EOF

echo "✅ $ENV_FILE 已生成"
