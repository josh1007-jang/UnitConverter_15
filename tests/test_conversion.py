"""Track B (Logic) — 변환 TC. PRD §9.1 T-CNV-01~04."""

import pytest

from unit_converter.application.conversion_service import convert_to_all_targets
from unit_converter.application.input_parser import parse_input
from unit_converter.domain.converter import convert
from unit_converter.domain.registry import UnitRegistry
from unit_converter.infrastructure.formatters.text import TextFormatter


def test_t_cnv_01_meter_to_feet_yard_rounded_excludes_source(default_units_per_meter):
    registry = UnitRegistry(default_units_per_meter)

    # Given: meter:2.5, default registry (meter, feet, yard)
    # When: convert_to_all_targets + text format
    # Then: feet≈8.2, yard≈2.7 (1자리 반올림, O2), meter 행 없음 (O1)
    parsed = parse_input("meter:2.5", registry)
    result = convert_to_all_targets(parsed, registry)
    output = TextFormatter().format(result)

    lines = output.strip().split("\n")
    assert lines == [
        "2.5 meter = 8.2 feet",
        "2.5 meter = 2.7 yard",
    ]


def test_t_cnv_02_feet_to_meter(default_units_per_meter):
    registry = UnitRegistry(default_units_per_meter)

    # Given: feet:3.28084, default registry
    # When: convert(3.28084, "feet", "meter", registry)
    # Then: meter≈1.0 (허용 오차 내)
    result = convert(3.28084, "feet", "meter", registry)
    assert result == pytest.approx(1.0)


def test_t_cnv_03_yard_to_meter(default_units_per_meter):
    registry = UnitRegistry(default_units_per_meter)

    # Given: yard:1.09361, default registry
    # When: convert(1.09361, "yard", "meter", registry)
    # Then: meter≈1.0 (허용 오차 내)
    result = convert(1.09361, "yard", "meter", registry)
    assert result == pytest.approx(1.0)


def test_t_cnv_04_feet_to_yard_via_meter(default_units_per_meter):
    registry = UnitRegistry(default_units_per_meter)

    # Given: feet → yard 변환, meter 경유 (NFR4)
    # When: convert(3.28084, "feet", "yard", registry)
    # Then: README 상수(3.28084, 1.09361) 기반 비율과 일치 → 1.09361 yard
    result = convert(3.28084, "feet", "yard", registry)
    assert result == pytest.approx(1.09361)
