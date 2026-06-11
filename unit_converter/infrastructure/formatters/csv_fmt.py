from unit_converter.domain.models import ConversionResult


class CsvFormatter:
    def format(self, result: ConversionResult) -> str:
        lines = ["source_unit,source_value,target_unit,target_value"]
        for line in result.conversions:
            target_value = round(line.value, 1)
            lines.append(
                f"{result.source_unit},{result.source_value},"
                f"{line.target_unit},{target_value:.1f}"
            )
        return "\n".join(lines)
