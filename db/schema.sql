-- Normalized 3NF schema for QA test telemetry

CREATE TABLE IF NOT EXISTS test_runs (
    run_id INTEGER PRIMARY KEY AUTOINCREMENT,
    started_at TEXT NOT NULL,
    environment TEXT DEFAULT 'local',
    total_tests INTEGER DEFAULT 0,
    passed_tests INTEGER DEFAULT 0,
    failed_tests INTEGER DEFAULT 0
);

CREATE TABLE IF NOT EXISTS test_cases (
    case_id INTEGER PRIMARY KEY AUTOINCREMENT,
    suite TEXT NOT NULL,
    test_name TEXT NOT NULL UNIQUE
);

CREATE TABLE IF NOT EXISTS test_results (
    result_id INTEGER PRIMARY KEY AUTOINCREMENT,
    run_id INTEGER NOT NULL,
    case_id INTEGER NOT NULL,
    status TEXT NOT NULL CHECK(status IN ('PASSED', 'FAILED', 'SKIPPED')),
    duration_ms REAL NOT NULL,
    error_message TEXT,
    FOREIGN KEY (run_id) REFERENCES test_runs(run_id),
    FOREIGN KEY (case_id) REFERENCES test_cases(case_id)
);