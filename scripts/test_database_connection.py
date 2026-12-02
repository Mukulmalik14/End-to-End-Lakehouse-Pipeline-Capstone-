
from sqlalchemy import text

from ecommerce_lakehouse.database.connection import (
    engine,
    test_connection,
    get_database_info,
)


def main():

    print("\nChecking PostgreSQL connection...")

    # Test connection
    result = test_connection()

    print(f"Connection successful: {result}")

    # Get database information
    info = get_database_info()

    print("\nDatabase Information")
    print("--------------------")
    print(f"Database: {info['database_name']}")
    print(f"User: {info['database_user']}")
    print(f"Time: {info['current_time']}")

    # Read table counts
    query = text("""
        SELECT 'customers' AS table_name, COUNT(*) AS total
        FROM customers

        UNION ALL

        SELECT 'categories', COUNT(*) FROM categories

        UNION ALL

        SELECT 'products', COUNT(*) FROM products

        UNION ALL

        SELECT 'orders', COUNT(*) FROM orders

        UNION ALL

        SELECT 'order_items', COUNT(*) FROM order_items

        UNION ALL

        SELECT 'payments', COUNT(*) FROM payments;
    """)

    print("\nTable Record Counts")
    print("-------------------")

    with engine.connect() as connection:
        results = connection.execute(query)

        for row in results:
            print(f"{row.table_name}: {row.total}")

    engine.dispose()


if __name__ == "__main__":
    main()
