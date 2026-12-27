import math


def quote(value):
    if value is None:
        return "NULL"

    if isinstance(value, bool):
        return "1" if value else "0"

    if isinstance(value, (int, float)):
        if not math.isfinite(value):
            raise ValueError("Invalid number.")
        return str(value)

    raw = str(value).encode("utf-8").hex()

    return (
        f"CONVERT(X'{raw}' USING utf8mb4) COLLATE utf8mb4_unicode_ci"
        if raw else "''"
    )


def bind(statement, values):
    parts = statement.split("?")

    if len(parts) != len(values) + 1:
        raise ValueError("Incorrect SQL parameter count.")

    return "".join(
        part + (quote(values[i]) if i < len(values) else "")
        for i, part in enumerate(parts)
    )