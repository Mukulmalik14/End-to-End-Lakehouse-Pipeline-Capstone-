
from sqlalchemy import create_engine, text
from sqlalchemy.engine import URL

from ecommerce_lakehouse.config.settings import settings


# Build the PostgreSQL connection URL safely.
# URL.create handles special characters in passwords.
DATABASE_URL = URL.create(
    drivername="postgresql+psycopg",
    username=settings.postgres_user,
    password=settings.postgres_password,
    host=settings.postgres_host,
    port=settings.postgres_port,
    database=settings.postgres_db,
)


# Create the SQLAlchemy engine.
engine = create_engine(
    DATABASE_URL,
    pool_pre_ping=True,
    echo=False,
)


def test_connection():
    """Check whether PostgreSQL is reachable."""

    with engine.connect() as connection:
        result = connection.execute(text("SELECT 1"))

        return result.scalar_one()


def get_database_info():
    """Retrieve basic information about the connected database."""

    query = text("""
        SELECT
            current_database() AS database_name,
            current_user AS database_user,
            current_timestamp AS current_time;
    """)

    with engine.connect() as connection:
        result = connection.execute(query)

        return result.mappings().one()
