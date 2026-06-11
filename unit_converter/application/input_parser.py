from unit_converter.domain.models import ParsedInput
from unit_converter.domain.registry import UnitRegistry
from unit_converter.exceptions import ValidationError


class InputParser:
    def parse(self, raw: str, registry: UnitRegistry) -> ParsedInput:
        if ":" not in raw:
            raise ValidationError("Invalid format. Use unit:value (ex: meter:2.5)")

        unit, value_str = raw.split(":", 1)

        try:
            value = float(value_str)
        except ValueError:
            raise ValidationError(f"Invalid number: {value_str}")

        if value < 0:
            raise ValidationError("Value must be 0 or greater")

        if not registry.has_unit(unit):
            raise ValidationError(f"Unknown unit: {unit}")

        return ParsedInput(unit=unit, value=value)


def parse_input(raw: str, registry: UnitRegistry) -> ParsedInput:
    return InputParser().parse(raw, registry)
