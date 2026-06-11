"""Shared fixtures — SSOT for GREEN phase (PRD §3.1, §5.1)."""

from pathlib import Path

import pytest

# 1 meter = ratio units (units_per_meter)
DEFAULT_UNITS_PER_METER = {
    "meter": 1.0,
    "feet": 3.28084,
    "yard": 1.09361,
}

DEFAULT_UNITS_JSON = {
    "base_unit": "meter",
    "units": DEFAULT_UNITS_PER_METER,
}


@pytest.fixture
def default_units_per_meter():
    """Track B — 기본 3단위 비율 SSOT."""
    return dict(DEFAULT_UNITS_PER_METER)


DEFAULT_UNITS_YAML = """\
base_unit: meter
units:
  meter: 1.0
  feet: 3.28084
  yard: 1.09361
"""


@pytest.fixture
def units_yaml_path(tmp_path):
    """Track B — T-CFG-02용 YAML 설정 파일 경로 (Phase B, AC8)."""
    path = tmp_path / "units.yaml"
    path.write_text(DEFAULT_UNITS_YAML, encoding="utf-8")
    return path


@pytest.fixture
def units_json_path(tmp_path):
    """Track B — T-CFG-01용 설정 파일 경로 (Phase B)."""
    import json

    path = tmp_path / "units.json"
    path.write_text(json.dumps(DEFAULT_UNITS_JSON), encoding="utf-8")
    return path


@pytest.fixture
def project_units_json_path():
    """Track B — config/units.json (GREEN 시 생성 예정)."""
    return Path(__file__).resolve().parent.parent / "config" / "units.json"
