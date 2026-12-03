from __future__ import annotations

import os
from getpass import getpass

from dotenv import load_dotenv

def get_api_key(cli_value: str | None = None, prompt: bool = False) -> str | None:
    load_dotenv()
    api_key = cli_value or os.getenv("HIBP_API_KEY")
    if not api_key and prompt:
        api_key = getpass("Enter your HIBP API key here: ")
    return api_key or None

def get_setting(name: str) -> str | None:
    load_dotenv()
    value = os.getenv(name)
    value = value.strip() if value else ""
    return value or None

def get_input(env_var: str, prompt_text: str) -> str:
    return get_setting(env_var) or input(prompt_text).strip()
