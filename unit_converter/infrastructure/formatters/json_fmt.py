import json

from unit_converter.domain.models import ConversionResult


class JsonFormatter:
    def format(self, result: ConversionResult) -> str:
        data = {
            "source": {
                "unit": result.source_unit,
                "value": result.source_value,
            },
            "conversions": [
                {
                    "unit": line.target_unit,
                    "value": round(line.value, 1),
                }
                for line in result.conversions
            ],
        }
        return json.dumps(data)
