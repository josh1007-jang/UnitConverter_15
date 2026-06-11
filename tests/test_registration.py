"""Track A (Registration) — 동적 등록 TC. PRD §9.3 T-REG-01."""

import pytest

from unit_converter.application.conversion_service import convert_to_all_targets
from unit_converter.application.input_parser import parse_input
from unit_converter.application.registration_parser import parse_registration
from unit_converter.domain.registry import UnitRegistry
from unit_converter.exceptions import ValidationError


def test_t_reg_01_register_cubit_then_convert(default_units_per_meter):
    registry = UnitRegistry(default_units_per_meter)

    # Given: "1 cubit = 0.4572 meter" 등록 후 cubit:1
    # When: parse_registration → registry.register → convert_to_all_targets
    # Then: meter≈0.4572
    unit_name, units_per_meter = parse_registration("1 cubit = 0.4572 meter")
    registry.register(unit_name, units_per_meter)

    parsed = parse_input("cubit:1", registry)
    result = convert_to_all_targets(parsed, registry)

    meter_conversion = next(c for c in result.conversions if c.target_unit == "meter")
    assert meter_conversion.value == pytest.approx(0.4572)


@pytest.mark.parametrize(
    "raw",
    [
        "cubit = 0.4572 meter",
        "1 cubit = 0.4572 feet",
        "1 cubit = abc meter",
    ],
)
def test_t_reg_02_invalid_registration_format_raises(raw):
    # Given: V5 위반 등록 문자열
    # When: parse_registration(raw)
    # Then: ValidationError
    with pytest.raises(ValidationError):
        parse_registration(raw)
