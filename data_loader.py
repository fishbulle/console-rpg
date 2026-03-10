import json
from pathlib import Path

BASE_DIR = Path(__file__).parent
DATA_DIR = BASE_DIR / "data"


def load_json(filename):
    path = DATA_DIR / filename
    with open(path, "r") as f:
        return json.load(f)


# Load all game data
rooms = load_json("rooms.json")
enemies = load_json("enemies.json")
items = load_json("items.json")
