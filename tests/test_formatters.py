"""Track B (Boundary) — 출력 포맷 TC. PRD §9.3 T-FMT-01~03, §5.2."""

import pytest


def test_t_fmt_01_json_output_schema(default_units_per_meter):
    # Given: meter:2.5, format=json
    # When: convert_to_all_targets → JsonFormatter.format
    # Then: §5.2 JSON 스키마 (source + conversions[], meter 행 없음)
    pytest.fail("RED: T-FMT-01 — 구현 없음, 의도적 실패")


def test_t_fmt_02_csv_output_header_and_rows(default_units_per_meter):
    # Given: meter:2.5, format=csv
    # When: convert_to_all_targets → CsvFormatter.format
    # Then: §5.2 CSV 헤더·행 (source_unit,source_value,target_unit,target_value)
    pytest.fail("RED: T-FMT-02 — 구현 없음, 의도적 실패")


def test_t_fmt_03_table_output_columns_and_rows(default_units_per_meter):
    # Given: meter:2.5, format=table
    # When: convert_to_all_targets → TableFormatter.format
    # Then: 표 열 Source | Target | Value, target 단위별 1행
    pytest.fail("RED: T-FMT-03 — 구현 없음, 의도적 실패")
