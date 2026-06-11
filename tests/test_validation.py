"""Track A (Validation) — 입력 검증 TC. PRD §9.2 T-VAL-01~04."""

import pytest

from unit_converter.application.input_parser import parse_input
from unit_converter.domain.registry import UnitRegistry
from unit_converter.exceptions import ValidationError


def test_t_val_01_missing_colon_raises_format_error(default_units_per_meter):
    registry = UnitRegistry(default_units_per_meter)

    # Given: raw input "meter" (':' 없음)
    # When: parse_input("meter", registry)
    # Then: ValidationError — 형식 오류 (V1)
    with pytest.raises(ValidationError):
        parse_input("meter", registry)


def test_t_val_02_non_numeric_value_raises(default_units_per_meter):
    registry = UnitRegistry(default_units_per_meter)

    # Given: raw input "meter:abc"
    # When: parse_input("meter:abc", registry)
    # Then: ValidationError — 숫자 오류 (V2)
    with pytest.raises(ValidationError):
        parse_input("meter:abc", registry)


def test_t_val_03_negative_value_raises(default_units_per_meter):
    registry = UnitRegistry(default_units_per_meter)

    # Given: raw input "meter:-1"
    # When: parse_input("meter:-1", registry)
    # Then: ValidationError — 음수 오류 (V3)
    with pytest.raises(ValidationError):
        parse_input("meter:-1", registry)


def test_t_val_04_unknown_unit_raises(default_units_per_meter):
    registry = UnitRegistry(default_units_per_meter)

    # Given: raw input "mile:1"
    # When: parse_input("mile:1", registry)
    # Then: ValidationError — unknown unit (V4)
    with pytest.raises(ValidationError):
        parse_input("mile:1", registry)
