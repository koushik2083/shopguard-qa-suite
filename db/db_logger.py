import sqlite3
from datetime import datetime, timezone
from pathlib import Path

DB_PATH = Path(__file__).parent / "shopguard.db"
SCHEMA_PATH = Path(__file__).parent / "schema.sql"


def init_db():
    conn = sqlite3.connect(DB_PATH)
    with open(SCHEMA_PATH, "r", encoding="utf-8") as f:
        conn.executescript(f.read())
    conn.commit()
    return conn


def start_run(environment="local"):
    conn = init_db()
    cursor = conn.cursor()
    now = datetime.now(timezone.utc).isoformat()
    cursor.execute(
        "INSERT INTO test_runs (started_at, environment) VALUES (?, ?)",
        (now, environment),
    )
    run_id = cursor.lastrowid
    conn.commit()
    conn.close()
    return run_id


def log_result(run_id, suite, test_name, status, duration_ms, error_message=None):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute(
        "INSERT OR IGNORE INTO test_cases (suite, test_name) VALUES (?, ?)",
        (suite, test_name),
    )
    cursor.execute("SELECT case_id FROM test_cases WHERE test_name = ?", (test_name,))
    case_id = cursor.fetchone()[0]

    cursor.execute(
        """
        INSERT INTO test_results (run_id, case_id, status, duration_ms, error_message)
        VALUES (?, ?, ?, ?, ?)
        """,
        (run_id, case_id, status, round(duration_ms, 2), error_message),
    )
    conn.commit()
    conn.close()


def finish_run(run_id, total, passed, failed):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute(
        """
        UPDATE test_runs
        SET total_tests = ?, passed_tests = ?, failed_tests = ?
        WHERE run_id = ?
        """,
        (total, passed, failed, run_id),
    )
    conn.commit()
    conn.close()