from db.db_logger import start_run, log_result, finish_run

_run_stats = {"run_id": None, "total": 0, "passed": 0, "failed": 0}


def pytest_sessionstart(session):
    _run_stats["run_id"] = start_run(environment="local")
    _run_stats["total"] = 0
    _run_stats["passed"] = 0
    _run_stats["failed"] = 0


def pytest_runtest_logreport(report):
    if report.when == "call":
        suite = report.nodeid.split("::")[0]
        test_name = report.nodeid
        duration_ms = report.duration * 1000
        status = report.outcome.upper()
        error_msg = str(report.longrepr) if report.failed else None

        _run_stats["total"] += 1
        if status == "PASSED":
            _run_stats["passed"] += 1
        elif status == "FAILED":
            _run_stats["failed"] += 1

        log_result(
            _run_stats["run_id"],
            suite,
            test_name,
            status,
            duration_ms,
            error_msg,
        )


def pytest_sessionfinish(session, exitstatus):
    finish_run(
        _run_stats["run_id"],
        _run_stats["total"],
        _run_stats["passed"],
        _run_stats["failed"],
    )