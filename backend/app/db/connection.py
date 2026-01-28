from sqlalchemy import create_engine

ENGINE = create_engine(
    "postgresql+psycopg2://user:password@aurora-endpoint:5432/dbname",
    pool_size=5,
    max_overflow=2
)
