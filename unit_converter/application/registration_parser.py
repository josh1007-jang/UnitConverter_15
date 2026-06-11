from unit_converter.exceptions import ValidationError


def parse_registration(raw: str) -> tuple[str, float]:
    if "=" not in raw:
        raise ValidationError("Invalid registration format. Use: 1 name = ratio meter")

    left, right = raw.split("=", 1)
    left_parts = left.strip().split()
    right_parts = right.strip().split()

    if len(left_parts) != 2 or left_parts[0] != "1":
        raise ValidationError("Invalid registration format. Use: 1 name = ratio meter")

    if len(right_parts) != 2 or right_parts[1] != "meter":
        raise ValidationError("Invalid registration format. Use: 1 name = ratio meter")

    unit_name = left_parts[1]

    try:
        meters_per_unit = float(right_parts[0])
    except ValueError:
        raise ValidationError(f"Invalid number: {right_parts[0]}")

    units_per_meter = 1.0 / meters_per_unit
    return unit_name, units_per_meter
