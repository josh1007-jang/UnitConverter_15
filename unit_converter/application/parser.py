from unit_converter.domain.registry import UnitRegistry
from unit_converter.exceptions import ValidationError


def parse_input(raw: str, registry: UnitRegistry):
    if ":" not in raw:
        raise ValidationError("Invalid format. Use unit:value (ex: meter:2.5)")
