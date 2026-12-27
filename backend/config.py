import json
import os
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def settings():
    default = ROOT / "config.local.json"
    path = Path(os.environ["EDUADAPT_CONFIG"]) if "EDUADAPT_CONFIG" in os.environ else (
        default if default.exists() else ROOT / "config.example.json")
    data = json.loads(path.read_text(encoding="utf-8-sig"))
    if not re.fullmatch(r"[A-Za-z][A-Za-z0-9_]*", data["database"]):
        raise ValueError("Database name must contain letters, numbers or underscores.")
    return data
