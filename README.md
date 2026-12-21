# ShopGuard QA Suite

An end-to-end QA automation and telemetry platform combining **Playwright (Page Object Model)** UI tests, **REST API** contract checks, a normalized **3NF SQLite** telemetry database, and automated **GitHub Actions CI/CD** reporting.

## Architecture
- `pages/` — Page Object Model classes for UI flows (`saucedemo.com`)
- `tests/ui/` — Playwright browser automation tests
- `tests/api/` — REST API contract tests (`fakestoreapi.com`)
- `db/` — Normalized SQLite schema (`schema.sql`), pytest logger (`db_logger.py`), and SQL audit script (`audit_report.py`)
- `conftest.py` — Pytest hooks that automatically log every run and test duration to SQLite
- `.github/workflows/qa-pipeline.yml` — Scheduled CI/CD workflow that runs the full suite and uploads HTML reports

## Quick Start
```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
playwright install chromium
