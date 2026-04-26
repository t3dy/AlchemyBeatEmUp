"""
01_init_db.py — initialize alchemical_images.db from schema.sql

Idempotent: re-running drops nothing; uses CREATE TABLE IF NOT EXISTS.
"""
import sqlite3
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DB_PATH = ROOT / "db" / "alchemical_images.db"
SCHEMA_PATH = Path(__file__).parent / "schema.sql"


def main():
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    schema_sql = SCHEMA_PATH.read_text(encoding="utf-8")
    conn = sqlite3.connect(DB_PATH)
    try:
        conn.executescript(schema_sql)
        conn.execute(
            "INSERT INTO pipeline_log (script, action, table_name, rows_affected, notes) "
            "VALUES (?, ?, ?, ?, ?)",
            ("01_init_db.py", "INIT", "all", 0, f"Schema applied at {DB_PATH}"),
        )
        conn.commit()
    finally:
        conn.close()
    print(f"OK: schema applied -> {DB_PATH}")


if __name__ == "__main__":
    main()
