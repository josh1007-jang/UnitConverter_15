import json
from pathlib import Path

import yaml

from unit_converter.domain.registry import UnitRegistry


def _parse_config_data(data: dict) -> UnitRegistry:
    return UnitRegistry(data["units"])


def load_registry(path: str | Path) -> UnitRegistry:
    path = Path(path)
    with open(path, encoding="utf-8") as file:
        if path.suffix.lower() in {".yaml", ".yml"}:
            data = yaml.safe_load(file)
        else:
            data = json.load(file)
    return _parse_config_data(data)
