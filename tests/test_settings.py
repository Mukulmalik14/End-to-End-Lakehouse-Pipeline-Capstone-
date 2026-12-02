from ecommerce_lakehouse.config.settings import settings


def test_database_configuration():

    assert settings.postgres_host == "localhost"
    assert settings.postgres_port == 5433
    assert settings.postgres_db == "ecommerce_source"


def test_aws_configuration():

    assert settings.aws_region == "ap-south-1"