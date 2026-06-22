from fastapi import FastAPI
from sqlalchemy import create_engine, text
import os

app = FastAPI()

DB_HOST = os.getenv("DB_HOST", "localhost")
DB_PORT = os.getenv("DB_PORT", "5432")
DB_NAME = os.getenv("DB_NAME", "employeesdb")
DB_USER = os.getenv("DB_USER", "postgres")
DB_PASSWORD = os.getenv("DB_PASSWORD", "postgres")

DATABASE_URL = (
    f"postgresql://{DB_USER}:{DB_PASSWORD}"
    f"@{DB_HOST}:{DB_PORT}/{DB_NAME}"
)

engine = create_engine(
    DATABASE_URL,
    pool_size=5,
    max_overflow=10
)

@app.get("/")
def health():
    return {"status": "healthy"}

@app.get("/employees")
def get_employees():

    with engine.connect() as conn:

        result = conn.execute(
            text(
                """
                SELECT *
                FROM employees
                """
            )
        )

        rows = [dict(row._mapping) for row in result]

    return rows
