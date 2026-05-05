import os
from typing import Dict

import psycopg2
from dotenv import load_dotenv

load_dotenv()

DB_CONFIG: Dict[str, str] = {
    "host": os.getenv("DB_HOST", "localhost"),
    "port": os.getenv("DB_PORT", "5432"),
    "user": os.getenv("DB_USER", "postgres"),
    "password": os.getenv("DB_PASSWORD", "postgres"),
    "dbname": os.getenv("DB_NAME", "ford_workshop"),
}

MAINTENANCE_DB = os.getenv("DB_MAINTENANCE", "postgres")


def get_connection(dbname: str | None = None):
    """Повертає підключення до PostgreSQL."""
    config = DB_CONFIG.copy()
    if dbname is not None:
        config["dbname"] = dbname
    return psycopg2.connect(**config)
