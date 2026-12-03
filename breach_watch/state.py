from __future__ import annotations

import json
import os
import sys
from typing import Any, Dict

def load_state(state_path: str) -> Dict[str, Any]:
    if not os.path.exists(state_path):
        return {}
    try:
        with open(state_path, "r", encoding="utf-8") as f:
            state = json.load(f)
    except (OSError, json.JSONDecodeError) as e:
        print(f"Warning: could not read state file {state_path}: {e}", file=sys.stderr)
        return {}
    if not isinstance(state, dict):
        print(f"Warning: state file {state_path} is not a JSON object; starting fresh.", file=sys.stderr)
        return {}
    return state

def save_state(state_path: str, state: Dict[str, Any]) -> None:
    state_dir = os.path.dirname(state_path)
    if state_dir:
        os.makedirs(state_dir, exist_ok=True)
    tmp_path = f"{state_path}.tmp"
    with open(tmp_path, "w", encoding="utf-8") as f:
        json.dump(state, f, indent=2, ensure_ascii=False)
    os.replace(tmp_path, state_path)
