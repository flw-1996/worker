
AGENT_CONFIGS = {
    "mcg": {
        "backend_agent_name": "MCG Agent",
        "kiro_agent_name": "mcg-agent",
        "frontend_agent_name": "@mcg"
    },
    "moshell-coder": {
        "backend_agent_name": "Moshell Coder",
        "kiro_agent_name": "mcg-coder",
        "frontend_agent_name": "@moshell-coder"
    },
    "trg": {
        "backend_agent_name": "TRG Agent",
        "kiro_agent_name": "trg-agent",
        "frontend_agent_name": "@trg"
    },
    "mkr": {
        "backend_agent_name": "MKR Agent",
        "frontend_agent_name": "@mkr"
    },
    "3gpp": {
        "backend_agent_name": "3GPP Agent",
        "frontend_agent_name": "@3gpp"
    },
    "vizcraft": {
        "backend_agent_name": "vizcraft-agent",
        "kiro_agent_name": "vizcraft-agent",
        "frontend_agent_name": "@vizcraft"
    },
    "mia": {
        "backend_agent_name": "MIA Agent",
        "kiro_agent_name": "mia-agent",
        "frontend_agent_name": "@mia"
    },
    "dcgm-analyzer": {
        "backend_agent_name": "DCGM Analyzer",
        "kiro_agent_name": "dcgm-analyzer-agent",
        "frontend_agent_name": "@dcgm-analyzer"
    },
    "plantuml": {
        "backend_agent_name": "PlantUML Agent",
        "kiro_agent_name": "plantuml-agent",
        "frontend_agent_name": "@plantuml"
    },
    "gtms": {
        "backend_agent_name": "GTMS Agent",
        "frontend_agent_name": "@gtms"
    }
}

KIROCLI_MODELS = ["claude-sonnet-4.5",
                  "claude-haiku-4.5",
                  "claude-opus-4.6",
                  "claude-opus-4.5",
                  "claude-sonnet-4.6",
                  "DeepSeek 3.2",
                  "MiniMax M2.5",
                  "Qwen3 Coder Next"]

def get_backend_agent(agent: str) -> str:
    if agent and agent.startswith('@'):
        agent = agent[1:]

    config = AGENT_CONFIGS.get(agent)
    if config:
        return config["backend_agent_name"]

    return agent
