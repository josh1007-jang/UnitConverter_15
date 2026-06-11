"""Track B (Boundary) — 설정 로드 TC. PRD §9.3 T-CFG-01."""

import pytest


def test_t_cfg_01_load_units_json_matches_t_cnv_01(units_json_path):
    # Given: units.json (base_unit=meter, meter/feet/yard 비율)
    # When: load_registry(units_json_path) → convert_to_all_targets("meter:2.5")
    # Then: T-CNV-01과 동일 (feet≈8.2, yard≈2.7, meter 행 없음)
    pytest.fail("RED: T-CFG-01 — 구현 없음, 의도적 실패")
