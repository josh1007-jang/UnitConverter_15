"""Track B (Boundary) — 출력 포맷 TC. PRD §9.3 T-FMT-01~03, §5.2."""

import json

from unit_converter.application.conversion_service import convert_to_all_targets
from unit_converter.application.input_parser import parse_input
from unit_converter.domain.registry import UnitRegistry
from unit_converter.infrastructure.formatters.csv_fmt import CsvFormatter
from unit_converter.infrastructure.formatters.json_fmt import JsonFormatter
from unit_converter.infrastructure.formatters.table import TableFormatter


def test_t_fmt_01_json_output_schema(default_units_per_meter):
    registry = UnitRegistry(default_units_per_meter)

    # Given: meter:2.5, format=json
    # When: convert_to_all_targets → JsonFormatter.format
    # Then: §5.2 JSON 스키마 (source + conversions[], meter 행 없음)
    parsed = parse_input("meter:2.5", registry)
    result = convert_to_all_targets(parsed, registry)
    output = JsonFormatter().format(result)
    data = json.loads(output)

    assert data == {
        "source": {"unit": "meter", "value": 2.5},
        "conversions": [
            {"unit": "feet", "value": 8.2},
            {"unit": "yard", "value": 2.7},
        ],
    }


def test_t_fmt_02_csv_output_header_and_rows(default_units_per_meter):
    registry = UnitRegistry(default_units_per_meter)

    # Given: meter:2.5, format=csv
    # When: convert_to_all_targets → CsvFormatter.format
    # Then: §5.2 CSV 헤더·행 (source_unit,source_value,target_unit,target_value)
    parsed = parse_input("meter:2.5", registry)
    result = convert_to_all_targets(parsed, registry)
    output = CsvFormatter().format(result)

    assert output == (
        "source_unit,source_value,target_unit,target_value\n"
        "meter,2.5,feet,8.2\n"
        "meter,2.5,yard,2.7"
    )


def test_t_fmt_03_table_output_columns_and_rows(default_units_per_meter):
    registry = UnitRegistry(default_units_per_meter)

    # Given: meter:2.5, format=table
    # When: convert_to_all_targets → TableFormatter.format
    # Then: 표 열 Source | Target | Value, target 단위별 1행
    parsed = parse_input("meter:2.5", registry)
    result = convert_to_all_targets(parsed, registry)
    output = TableFormatter().format(result)

    assert output == (
        "Source | Target | Value\n"
        "meter | feet | 8.2\n"
        "meter | yard | 2.7"
    )
