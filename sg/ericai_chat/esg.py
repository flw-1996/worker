"""
Elia CLI
"""

import asyncio
import os
import pathlib
import sys
from textwrap import dedent
import tomllib
from typing import Any, Optional, Tuple

sys.path.append(os.path.dirname(os.path.abspath(__file__)))
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from aider.llm import litellm
litellm._load_litellm()
# import litellm.litellm_core_utils

# import litellm.litellm_core_utils.llm_response_utils

# import litellm.litellm_core_utils.llm_response_utils.get_api_base
# import litellm.realtime_api

# import litellm.router_utils
# import litellm.router_utils.pattern_match_deployments

def get_ericai_provider(  # noqa: PLR0915
    model: str,
    custom_llm_provider: Optional[str] = None,
    api_base: Optional[str] = None,
    api_key: Optional[str] = None,
    litellm_params: Optional[Any] = None,
) -> Tuple[str, str, Optional[str], Optional[str]]:
    """
    Returns the provider for a given model name - e.g. 'azure/chatgpt-v-2' -> 'azure'

    For router -> Can also give the whole litellm param dict -> this function will extract the relevant details

    Raises Error - if unable to map model to a provider

    Return model, custom_llm_provider, dynamic_api_key, api_base
    """
    return (model,"EricAI",None,None)

def monkey_patch_get_llm_provider():
    import litellm.litellm_core_utils.get_llm_provider_logic as x
    x.get_llm_provider = get_ericai_provider
    litellm._lazy_module.main.get_llm_provider = get_ericai_provider
    litellm._lazy_module.get_llm_provider = get_ericai_provider
    litellm._lazy_module.litellm_core_utils.llm_response_utils.get_api_base.get_llm_provider = get_ericai_provider
    litellm._lazy_module.realtime_api.get_llm_provider = get_ericai_provider
    litellm._lazy_module.router_utils.pattern_match_deployments.get_llm_provider = get_ericai_provider
    #litellm.proxy.auth.auth_checks.get_llm_provider = get_ericai_provider

monkey_patch_get_llm_provider()

from ericai_litellm import EricAILiteLLM, ericai_litellm


import click
from click_default_group import DefaultGroup

from rich.console import Console
from ericai_chat.config import EricAILaunchConfig 
from elia_chat.app import Elia
from elia_chat.database.import_chatgpt import import_chatgpt_data
from elia_chat.database.database import create_database, sqlite_file_name
from elia_chat.locations import config_file

console = Console()

def create_db_if_not_exists() -> None:
    if not sqlite_file_name.exists():
        click.echo(f"Creating database at {sqlite_file_name!r}")
        asyncio.run(create_database())

def load_or_create_config_file() -> dict[str, Any]:
    config = config_file()

    try:
        file_config = tomllib.loads(config.read_text())
    except FileNotFoundError:
        file_config = {}
        try:
            config.touch()
        except OSError:
            pass

    return file_config

@click.group(cls=DefaultGroup, default="default", default_if_no_args=True)
def cli() -> None:
    """Interact with large language models using your terminal."""
    register_ericai()


@cli.command()
@click.argument("prompt", nargs=-1, type=str, required=False)
@click.option(
    "-m",
    "--model",
    type=str,
    default="",
    help="The model to use for the chat",
)
@click.option(
    "-i",
    "--inline",
    is_flag=True,
    help="Run in inline mode, without launching full TUI.",
    default=False,
)
def default(prompt: tuple[str, ...], model: str, inline: bool) -> None:
    prompt = prompt or ("",)
    joined_prompt = " ".join(prompt)
    create_db_if_not_exists()
    file_config = load_or_create_config_file()
    cli_config = {}
    if model:
        cli_config["default_model"] = model

    launch_config: dict[str, Any] = {**file_config, **cli_config}
    app = Elia(EricAILaunchConfig(**launch_config), startup_prompt=joined_prompt)
    app.run(inline=inline)

@cli.command()
def reset() -> None:
    """
    Reset the database

    This command will delete the database file and recreate it.
    Previously saved conversations and data will be lost.
    """
    from rich.padding import Padding
    from rich.text import Text

    console.print(
        Padding(
            Text.from_markup(
                dedent(f"""\
[u b red]Warning![/]

[b red]This will delete all messages and chats.[/]

You may wish to create a backup of \
"[bold blue u]{str(sqlite_file_name.resolve().absolute())}[/]" before continuing.
            """)
            ),
            pad=(1, 2),
        )
    )
    if click.confirm("Delete all chats?", abort=True):
        sqlite_file_name.unlink(missing_ok=True)
        asyncio.run(create_database())
        console.print(f"♻️  Database reset @ {sqlite_file_name}")

@cli.command("import")
@click.argument(
    "file",
    type=click.Path(
        exists=True, dir_okay=False, path_type=pathlib.Path, resolve_path=True
    ),
)
def import_file_to_db(file: pathlib.Path) -> None:
    """
    Import ChatGPT Conversations

    This command will import the ChatGPT conversations from a local
    JSON file into the database.
    """
    asyncio.run(import_chatgpt_data(file=file))
    console.print(f"[green]ChatGPT data imported from {str(file)!r}")



def register_ericai():

    litellm._lazy_module.custom_provider_map = [ # 👈 KEY STEP - REGISTER HANDLER
        {"provider": "EricAI", "custom_handler": ericai_litellm}
    ]


if __name__ == "__main__":
    cli()
