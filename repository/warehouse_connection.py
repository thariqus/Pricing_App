import os
from dotenv import load_dotenv
from psycopg_pool import ConnectionPool
from psycopg.rows import dict_row

load_dotenv()

pool = ConnectionPool(
    conninfo=(
        f"host={os.getenv('WH_HOST')} "
        f"port={os.getenv('WH_PORT', 5432)} "
        f"dbname={os.getenv('WH_NAME')} "
        f"user={os.getenv('WH_USER')} "
        f"password={os.getenv('WH_PASSWORD') or os.getenv('WH_PASS')} "
        f"connect_timeout={os.getenv('WH_CONNECT_TIMEOUT', 10)}"
    ),
    min_size=1,
    max_size=10,
    timeout=10,
    open=False,  # lazy: don't connect at import time
    kwargs={
        "row_factory": dict_row,
        "options": f"-c search_path={os.getenv('WH_SCHEMA', 'staging')}",
    },
)


def get_connection():
    pool.open()  # no-op if already open
    return pool.connection()