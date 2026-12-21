import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).parent / "shopguard.db"


def print_audit_report():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    print("\n=== SHOPGUARD QA RUN HISTORY ===")
    runs = cursor.execute(
        "SELECT run_id, started_at, total_tests, passed_tests, failed_tests FROM test_runs ORDER BY run_id DESC LIMIT 5"
    ).fetchall()
    for r in runs:
        print(f"Run #{r[0]} | {r[1][:19]} | Total: {r[2]} | Passed: {r[3]} | Failed: {r[4]}")

    print("\n=== AVERAGE DURATION & PASS RATE BY TEST ===")
    stats = cursor.execute(
        """
        SELECT
            tc.test_name,
            COUNT(tr.result_id) AS executions,
            ROUND(AVG(tr.duration_ms), 2) AS avg_ms,
            ROUND(100.0 * SUM(CASE WHEN tr.status = 'PASSED' THEN 1 ELSE 0 END) / COUNT(*), 1) AS pass_rate_pct
        FROM test_cases tc
        JOIN test_results tr ON tc.case_id = tr.case_id
        GROUP BY tc.case_id, tc.test_name
        ORDER BY avg_ms DESC
        """
    ).fetchall()
    for s in stats:
        print(f"{s[0]} | Runs: {s[1]} | Avg: {s[2]} ms | Pass Rate: {s[3]}%")

    print("\n=== FLAKY TESTS (Both PASSED and FAILED seen) ===")
    flaky = cursor.execute(
        """
        SELECT tc.test_name
        FROM test_cases tc
        JOIN test_results tr ON tc.case_id = tr.case_id
        GROUP BY tc.case_id, tc.test_name
        HAVING COUNT(DISTINCT tr.status) > 1
        """
    ).fetchall()
    if not flaky:
        print("None detected! All tests are stable.")
    else:
        for f in flaky:
            print(f"- {f[0]}")

    conn.close()


if __name__ == "__main__":
    print_audit_report()