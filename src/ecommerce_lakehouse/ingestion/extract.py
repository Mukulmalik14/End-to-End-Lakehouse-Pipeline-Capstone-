from sqlalchemy import text

from ecommerce_lakehouse.database.connection import engine


# Tables that we want to ingest.
# We explicitly define these instead of accepting arbitrary table names.
SOURCE_TABLES = [
    "customers",
    "categories",
    "products",
    "orders",
    "order_items",
    "payments",
]

BATCH_SIZE = 500


def extract_table_in_batches(table_name: str, batch_size: int = BATCH_SIZE):
    """
    Extract PostgreSQL records in batches.

    Yields one batch at a time rather than loading
    the entire table into memory.
    """

    if table_name not in SOURCE_TABLES:
        raise ValueError(f"Unsupported source table: {table_name}")

    if batch_size <= 0:
        raise ValueError("Batch size must be greater than zero")

    query = text(
        f"SELECT * FROM public.{table_name} ORDER BY 1"
    )

    with engine.connect() as connection:

        streaming_connection = connection.execution_options(
            stream_results=True,
            max_row_buffer=batch_size,
        )

        result = streaming_connection.execute(query)

        try:
            while True:
                rows = result.mappings().fetchmany(batch_size)

                if not rows:
                    break

                yield [dict(row) for row in rows]

        finally:
            result.close()