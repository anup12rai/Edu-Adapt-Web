import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def config():
    path = ROOT / "config.local.json"
    return json.loads((path if path.exists() else ROOT / "config.example.json").read_text(encoding="utf-8"))
