"""Track B (Boundary) — 설정 로드 TC. PRD §9.3 T-CFG-01."""

from unit_converter.application.conversion_service import convert_to_all_targets
from unit_converter.application.input_parser import parse_input
from unit_converter.infrastructure.config_loader import load_registry
from unit_converter.infrastructure.formatters.text import TextFormatter


def test_t_cfg_01_load_units_json_matches_t_cnv_01(units_json_path):
    registry = load_registry(units_json_path)

    # Given: units.json (base_unit=meter, meter/feet/yard 비율)
    # When: load_registry(units_json_path) → convert_to_all_targets("meter:2.5")
    # Then: T-CNV-01과 동일 (feet≈8.2, yard≈2.7, meter 행 없음)
    parsed = parse_input("meter:2.5", registry)
    result = convert_to_all_targets(parsed, registry)
    output = TextFormatter().format(result)

    lines = output.strip().split("\n")
    assert lines == [
        "2.5 meter = 8.2 feet",
        "2.5 meter = 2.7 yard",
    ]


def test_t_cfg_02_load_units_yaml_matches_t_cnv_01(units_yaml_path):
    registry = load_registry(units_yaml_path)

    # Given: units.yaml (base_unit=meter, meter/feet/yard 비율)
    # When: load_registry(units_yaml_path) → convert_to_all_targets("meter:2.5")
    # Then: T-CNV-01과 동일 (AC8 — JSON/YAML SSOT)
    parsed = parse_input("meter:2.5", registry)
    result = convert_to_all_targets(parsed, registry)
    output = TextFormatter().format(result)

    lines = output.strip().split("\n")
    assert lines == [
        "2.5 meter = 8.2 feet",
        "2.5 meter = 2.7 yard",
    ]
