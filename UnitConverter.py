import argparse
from pathlib import Path

from unit_converter.application.conversion_service import convert_to_all_targets
from unit_converter.application.input_parser import parse_input
from unit_converter.application.registration_parser import parse_registration
from unit_converter.exceptions import ValidationError
from unit_converter.infrastructure.config_loader import load_registry
from unit_converter.infrastructure.formatters.csv_fmt import CsvFormatter
from unit_converter.infrastructure.formatters.json_fmt import JsonFormatter
from unit_converter.infrastructure.formatters.table import TableFormatter
from unit_converter.infrastructure.formatters.text import TextFormatter

CONFIG_PATH = Path(__file__).resolve().parent / "config" / "units.json"

FORMATTERS = {
    "text": TextFormatter(),
    "json": JsonFormatter(),
    "csv": CsvFormatter(),
    "table": TableFormatter(),
}


def main():
    arg_parser = argparse.ArgumentParser(description="Unit Converter")
    arg_parser.add_argument(
        "--format",
        default="text",
        choices=["text", "json", "csv", "table"],
        help="Output format (default: text)",
    )
    args = arg_parser.parse_args()

    registry = load_registry(CONFIG_PATH)
    formatter = FORMATTERS[args.format]
    input_str = input("Insert value for converting (ex: meter:2.5): ").strip()

    try:
        if input_str.startswith("1 ") and "=" in input_str:
            unit_name, units_per_meter = parse_registration(input_str)
            registry.register(unit_name, units_per_meter)
            print(f"Registered unit: {unit_name}")
            return

        parsed = parse_input(input_str, registry)
        result = convert_to_all_targets(parsed, registry)
        print(formatter.format(result))
    except ValidationError as error:
        print(error)


if __name__ == "__main__":
    main()
