from unit_converter.domain.models import ConversionResult


class TableFormatter:
    def format(self, result: ConversionResult) -> str:
        lines = ["Source | Target | Value"]
        for line in result.conversions:
            target_value = round(line.value, 1)
            lines.append(
                f"{result.source_unit} | {line.target_unit} | {target_value:.1f}"
            )
        return "\n".join(lines)
