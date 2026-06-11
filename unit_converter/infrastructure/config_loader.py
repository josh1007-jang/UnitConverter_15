import json
from pathlib import Path

from unit_converter.domain.registry import UnitRegistry


def load_registry(path: str | Path) -> UnitRegistry:
    with open(path, encoding="utf-8") as file:
        data = json.load(file)
    return UnitRegistry(data["units"])
