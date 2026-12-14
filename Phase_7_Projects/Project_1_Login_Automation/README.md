# Login Automation with Playwright

UI automation for the SauceDemo login and logout flows using Python, pytest, and Playwright.

## Setup

Run these commands from this project directory:

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
playwright install chromium
```

## Run tests

```powershell
pytest
```

The browser is configured to run visibly with a 500 ms delay between actions. The logout test pauses for 10 seconds after login and again after logout so both pages can be observed. To run only that flow:

```powershell
pytest tests/test_logout.py
```

## Reports and logs

- Pytest writes a self-contained HTML report to `reports/login_report.html` on each run.
- Python logs are written to `logs/automation.log` and printed to the terminal. Password values are never logged.
- When a test fails during its call phase, a full-page screenshot is saved in `reports/screenshots/` using the test name.

## Project layout

```text
pages/       Page object classes and locators
tests/       Login and logout test cases
test_data/   Data for parameterized negative login cases
reports/     HTML report and failure screenshots
logs/        Automation log file
config.py    Browser, timeout, and screenshot settings
conftest.py  Browser fixtures and failure screenshot handling
```
