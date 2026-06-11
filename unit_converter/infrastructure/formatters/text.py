from unit_converter.domain.models import ConversionResult


class TextFormatter:
    def format(self, result: ConversionResult) -> str:
        lines = []
        for line in result.conversions:
            target_value = round(line.value, 1)
            lines.append(
                f"{result.source_value} {result.source_unit} = "
                f"{target_value:.1f} {line.target_unit}"
            )
        return "\n".join(lines)
