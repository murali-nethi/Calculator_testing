from decimal import Decimal, InvalidOperation


NUMBER_ERROR = "Error: inputs must be valid numbers."
OPERATION_ERROR = "Error: operation must be add, subtract, or multiply."


def parse_number(raw_value: str) -> Decimal:
    value = raw_value.strip()
    if not value:
        raise InvalidOperation
    return Decimal(value)


def format_decimal(value: Decimal) -> str:
    normalized = value.normalize()
    if normalized == normalized.to_integral():
        return str(normalized.quantize(Decimal("1")))
    return format(normalized, "f").rstrip("0").rstrip(".")


def main() -> None:
    first_raw = input("Enter first number: ")
    second_raw = input("Enter second number: ")
    operation = input("Choose operation (add/subtract/multiply): ").strip()

    try:
        first_number = parse_number(first_raw)
        second_number = parse_number(second_raw)
    except InvalidOperation:
        print(NUMBER_ERROR)
        return

    if operation == "add":
        result = first_number + second_number
    elif operation == "subtract":
        result = first_number - second_number
    elif operation == "multiply":
        result = first_number * second_number
    else:
        print(OPERATION_ERROR)
        return

    print(f"Result: {format_decimal(result)}")


if __name__ == "__main__":
    main()
