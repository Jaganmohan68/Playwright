# SauceDemo Checkout Information Automation (Playwright Python)

UI automation for the SauceDemo (`https://www.saucedemo.com`) **Checkout: Your Information** form using Python, Pytest, Playwright, and Page Object Model (POM).

> **Note:** `https://www.saucedemo.com` does not have a user registration/sign-up page. Keeping `BASE_URL = "https://www.saucedemo.com"`, this project automates the authenticated **Checkout: Your Information** form (`checkout-step-one.html`) using verified live locators and validation messages.

## Setup (Windows CMD)

From the repository root (`playwright\`):

```cmd
venv\Scripts\activate.bat
pip install -r Phase_7_Projects\project_2_registration_automation\requirements.txt
playwright install chromium
```

## Run Tests

Navigate to this project folder:

```cmd
cd Phase_7_Projects\project_2_registration_automation
```

Run all tests (HTML report is generated automatically via `pytest.ini`):

```cmd
pytest
```

Run a specific test:

```cmd
pytest -k "test_valid_checkout_information"
```

Run by marker (`smoke`, `positive`, `negative`, `regression`):

```cmd
pytest -m smoke
```

## Reports, Logs, and Failure Screenshots

- **HTML report:** `reports/checkout_report.html`
- **Logs:** `logs/automation.log` (also printed to terminal)
- **Failure screenshots:** `screenshots/` (captured automatically when a test fails)

## Project Structure

```text
project_2_registration_automation/
├── pages/
│   └── checkout_info_page.py
├── tests/
│   └── test_checkout_info.py
├── test_data/
│   └── checkout_data.json
├── logs/
├── reports/
├── screenshots/
├── conftest.py
├── config.py
├── logger_config.py
└── pytest.ini
```
