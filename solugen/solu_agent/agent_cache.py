import os
import pickle
import threading
from typing import Dict, Any

class AgentCache:
    _instance = None
    _lock = threading.Lock()
    _agents: Dict[str, Any] = {}
    
    def __new__(cls):
        if cls._instance is None:
            with cls._lock:
                if cls._instance is None:
                    cls._instance = super().__new__(cls)
        return cls._instance
    
    def get_agent(self, agent_type: str):
        """获取缓存的agent实例"""
        return self._agents.get(agent_type)
    
    def set_agent(self, agent_type: str, agent_instance):
        """缓存agent实例"""
        self._agents[agent_type] = agent_instance
    
    def has_agent(self, agent_type: str) -> bool:
        """检查是否已缓存agent"""
        return agent_type in self._agents

# 全局缓存实例
agent_cache = AgentCache()