from dataclasses import dataclass


@dataclass
class ParsedInput:
    unit: str
    value: float


@dataclass
class ConversionLine:
    target_unit: str
    value: float


@dataclass
class ConversionResult:
    source_unit: str
    source_value: float
    conversions: list[ConversionLine]
