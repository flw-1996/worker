# Solu-Agent

基于Promptflow的多智能体系统，支持多种专业领域的AI助手。

## 项目结构

```
solu-agent/
├── flow.dag.yaml          # Promptflow流程定义
├── lang_entry.py          # 智能体统一入口
├── agent_mum/             # MUM智能体
├── agent_3gpp/            # 3GPP智能体
├── requirements.txt       # 项目依赖
└── .env                   # 环境配置
```

## 快速开始

### 1. 环境配置

创建`.env`文件：

```bash
# 禁用Azure连接
PROMPTFLOW_DISABLE_AZURE_TELEMETRY=true
PROMPTFLOW_NO_AZURE_AUTH=true
```

### 2. 安装依赖

```bash
pip install -r requirements.txt
```

### 3. 运行测试

```bash
# 基础测试
pf flow test --flow .

# 指定智能体和参数
pf flow run --flow . --input question="你的问题" --input agent="mum"

# API测试
pf flow serve --source . --port 8080 --host 0.0.0.0 --skip-open-browser
```

## 支持的智能体

- **mum**: MUM相关技术咨询
- **3gpp**: 3GPP标准和协议咨询

## API接口

通过`lang_entry.py`调用：

```python
from lang_entry import call_agent

result = call_agent(
    question="你的问题",
    agent="mum",
    chat_history=[]
)
```
```curl
curl -X POST http://localhost:8080/score \
  -H "Content-Type: application/json" \
  -d '{
    "question": "what is MUM?",
    "agent": "mum",
    "chat_history": []
  }'
```

## 生产环境启动

### 方式一：直接启动服务

```bash
# 启动HTTP服务
pf flow serve --source . --port 8080 --host 0.0.0.0

# 后台运行
nohup pf flow serve --source . --port 8080 --host 0.0.0.0 > app.log 2>&1 &
```

### 方式二：使用Docker部署

创建`Dockerfile`：

```dockerfile
FROM python:3.9-slim

WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt

COPY . .

EXPOSE 8080
CMD ["pf", "flow", "serve", "--source", ".", "--port", "8080", "--host", "0.0.0.0"]
```

构建和运行：

```bash
docker build -t solu-agent .
docker run -p 8080:8080 --env-file .env solu-agent
```

### 方式三：使用Gunicorn部署

```bash
# 安装gunicorn
pip install gunicorn

# 启动服务
gunicorn --bind 0.0.0.0:8080 --workers 4 --timeout 300 "promptflow.serving.app:create_app(flow_path='.')"
```

