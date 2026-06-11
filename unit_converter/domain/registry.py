class UnitRegistry:
    def __init__(self, units_per_meter: dict[str, float] | None = None):
        self._units = dict(units_per_meter or {})

    def register(self, name: str, units_per_meter: float) -> None:
        self._units[name] = units_per_meter

    def get_units_per_meter(self, name: str) -> float:
        return self._units[name]

    def all_units(self) -> list[str]:
        return list(self._units.keys())

    def has_unit(self, name: str) -> bool:
        return name in self._units
