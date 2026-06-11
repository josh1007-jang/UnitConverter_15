"""Track A (Registration) — 동적 등록 TC. PRD §9.3 T-REG-01."""

import pytest


def test_t_reg_01_register_cubit_then_convert(default_units_per_meter):
    # Given: "1 cubit = 0.4572 meter" 등록 후 cubit:1
    # When: parse_registration → registry.register → convert_to_all_targets
    # Then: meter≈0.4572
    pytest.fail("RED: T-REG-01 — 구현 없음, 의도적 실패")
