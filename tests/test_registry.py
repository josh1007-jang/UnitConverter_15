"""Golden Master — UnitRegistry 동작 고정 (PRD §8.7)."""

from unit_converter.domain.registry import UnitRegistry


def test_registry_stores_and_retrieves_units_per_meter(default_units_per_meter):
    registry = UnitRegistry(default_units_per_meter)

    assert registry.get_units_per_meter("meter") == 1.0
    assert registry.get_units_per_meter("feet") == 3.28084
    assert registry.get_units_per_meter("yard") == 1.09361


def test_registry_all_units_returns_registered_names(default_units_per_meter):
    registry = UnitRegistry(default_units_per_meter)

    assert set(registry.all_units()) == {"meter", "feet", "yard"}


def test_registry_has_unit(default_units_per_meter):
    registry = UnitRegistry(default_units_per_meter)

    assert registry.has_unit("meter") is True
    assert registry.has_unit("mile") is False


def test_registry_register_adds_dynamic_unit(default_units_per_meter):
    registry = UnitRegistry(default_units_per_meter)
    registry.register("cubit", 1.0 / 0.4572)

    assert registry.has_unit("cubit") is True
    assert registry.get_units_per_meter("cubit") == 1.0 / 0.4572
