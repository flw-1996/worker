
import os

from pydantic.v1 import BaseSettings
from pydantic.v1 import Field


class SoluGenControllerSettings(BaseSettings):

    server_port: int = Field(
        5000,
        description="Restful port",
    )

    chat_url: str = Field(
        "http://localhost:8014/score",
        description="chat_url remote url",
    )

    agent_url: str = Field(
        "http://localhost:8086/score",
        description='agent_url',
    )

    debug_print: bool = Field(
        False,
        description="Enable debug print statements",
    )

    pim_visualizer_base_url: str = Field(
        "https://solugen.cnbj.gic.ericsson.se/solu/tools/pim/visualizer",
        description="PIM Visualizer base URL, e.g. http://127.0.0.1:5000/solu/tools/pim/visualizer or https://solugen.cnbj.gic.ericsson.se/solu/tools/pim/visualizer",
    )

    class Config:
        env_prefix = "SOLU_GEN_CONTROLLER_"
        case_sensitive = False


solu_gen_controller_settings = SoluGenControllerSettings()


class SGDBSettings(BaseSettings):

    """ SoluGen的数据库配置信息
    """
    host: str = Field(
        '127.0.0.1',
        description="database host",
    )

    port: int = Field(
        3306,
        description="database port",
    )

    user: str = Field(
        ...,
        description="database username",
    )

    password: str = Field(
        ...,
        description="database password",
    )

    dbname: str = Field(
        'db_solugen',
        description="database name",
    )
    
    ca: str = Field(
        "",
        description="DigiCertGlobalRootCA.crt.pem path",
    )
    class Config:

        env_prefix = "SG_DB_"
        case_sensitive = False



sg_mysql_settings = SGDBSettings()


class SMTPSettings(BaseSettings):
    host: str = Field("email-smtp.eu-north-1.amazonaws.com")
    port: int = Field(587)
    username: str = Field("")
    password: str = Field("")
    from_addr: str = Field("")

    class Config:
        env_prefix = "SG_SMTP_"
        env_file = os.path.join(os.path.dirname(__file__), "common", ".env")
        case_sensitive = False


sg_smtp_settings = SMTPSettings()

