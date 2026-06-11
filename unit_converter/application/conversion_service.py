from unit_converter.domain.converter import convert
from unit_converter.domain.models import ConversionLine, ConversionResult, ParsedInput
from unit_converter.domain.registry import UnitRegistry


def convert_to_all_targets(parsed: ParsedInput, registry: UnitRegistry) -> ConversionResult:
    conversions = []
    for target_unit in registry.all_units():
        if target_unit == parsed.unit:
            continue
        converted = convert(parsed.value, parsed.unit, target_unit, registry)
        conversions.append(ConversionLine(target_unit=target_unit, value=converted))
    return ConversionResult(
        source_unit=parsed.unit,
        source_value=parsed.value,
        conversions=conversions,
    )
