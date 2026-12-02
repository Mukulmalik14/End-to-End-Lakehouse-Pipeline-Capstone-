import json

from datetime import date, datetime
from decimal import Decimal
from uuid import UUID


def serialize_value(value):
    """
    Convert PostgreSQL/Python values into JSON-compatible values.
    """

    if isinstance(value, Decimal):
        # Preserve monetary precision.
        return str(value)

    if isinstance(value, (datetime, date)):
        return value.isoformat()

    if isinstance(value, UUID):
        return str(value)

    raise TypeError(
        f"Unsupported data type: {type(value).__name__}"
    )


def records_to_jsonl(records: list[dict]) -> str:
    """
    Convert a list of records into JSON Lines format.
    """

    lines = []

    for record in records:
        line = json.dumps(
            record,
            default=serialize_value,
            ensure_ascii=False,
        )

        lines.append(line)

    return "\n".join(lines) + "\n"