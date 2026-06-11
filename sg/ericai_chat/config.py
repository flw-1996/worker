from elia_chat.config import EliaChatModel, LaunchConfig
from pydantic import AnyHttpUrl, BaseModel, ConfigDict, Field, SecretStr
from ericai import EricAI
from typing import Dict, Any, Optional

def get_deployment_status_emoji(deployment_status:Optional[Dict[str,Any]]) -> str:
    """
    Returns an emoji representing the deployment status of a model.

    Args:
        deployment_status (ModelStatus|None): The deployment status of the model.

    Returns:
        str: An emoji representing the deployment status.
            "❓" if the deployment status is None.
            "❌" if the deployment status is unhealthy.
            "✅" if the deployment status is healthy.
    """
    # DeploymentStatus has the following (at the moment)
    # UPDATING = "UPDATING"
    # HEALTHY = "HEALTHY"
    # UNHEALTHY = "UNHEALTHY"
    # UPSCALING = "UPSCALING"
    # DOWNSCALING = "DOWNSCALING"
    status_replicas="❓"
# print(f"AAAAAAAAAAAAA{deployment_status}")
    if deployment_status is None:
        return "❓"

    if deployment_status.get("status","") == "UNHEALTHY":
        return "❌"

    if deployment_status.get("running_replicas",0) > 0:
        status_replicas = "✅"*int(deployment_status["running_replicas"])
    else:
        status_replicas = "😴"
    
    if deployment_status.get("status","") == "HEALTHY": 
        return status_replicas
    elif deployment_status.get("status","") == "UPDATING":
            return "🔄" + status_replicas
    elif deployment_status.get("status","") == "UPSCALING":
        return "↗️" + status_replicas
    elif deployment_status.get("status","") == "DOWNSCALING":
        return "↘️" + status_replicas
    
    return "🤔"

class EricAILaunchConfig(LaunchConfig):

    



    def get_ericai_models() -> list[EliaChatModel]:
        
        ericai = EricAI()
        models = ericai.models.list()
        elia_list = [EliaChatModel(display_name=f"{get_deployment_status_emoji(deployment_status=model.deployment_status)} {model.id}",id=f"{model.id}",provider="EricAI",name=model.id,description=model.id ) for model in models]
        return elia_list
    
    default_model: str = Field(default="deepseek-ai/DeepSeek-R1-Distill-Qwen-32B")
    """The ID or name of the default model."""

    builtin_models: list[EliaChatModel] = Field(
        default_factory=get_ericai_models, init=False
    )


    @classmethod
    def get_current(cls) -> "EricAILaunchConfig":
        return cls()
