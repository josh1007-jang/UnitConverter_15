"""Golden Master — InputParser 동작 고정 (PRD §8.7)."""

from unit_converter.application.input_parser import InputParser
from unit_converter.domain.registry import UnitRegistry


def test_input_parser_parse_valid_input(default_units_per_meter):
    registry = UnitRegistry(default_units_per_meter)
    parser = InputParser()

    parsed = parser.parse("meter:2.5", registry)

    assert parsed.unit == "meter"
    assert parsed.value == 2.5
