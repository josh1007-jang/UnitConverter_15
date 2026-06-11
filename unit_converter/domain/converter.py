from unit_converter.domain.registry import UnitRegistry


def convert(value: float, from_unit: str, to_unit: str, registry: UnitRegistry) -> float:
    meters = value / registry.get_units_per_meter(from_unit)
    return meters * registry.get_units_per_meter(to_unit)
