# Playwright Automation Framework

A web UI automation testing framework built using **Python, Playwright and Pytest**, following the **Page Object Model (POM)** design pattern.

## Project Overview

This project automates web application testing using Playwright with Python. It currently includes OrangeHRM login automation, positive and negative login scenarios, dashboard validation, reusable fixtures and HTML test reporting.

## Technology Stack

- Python 3.15.3
- Playwright 1.66.1
- Pytest 9.2.0
- pytest-playwright 0.10.0
- pytest-html 4.2.0
- Chromium
- Page Object Model (POM)

## Features

- Browser automation using Playwright.
- Python-based test automation.
- Pytest test execution and assertions.
- Page Object Model implementation.
- Reusable fixtures using conftest.py.
- Data-driven testing using Pytest parametrization.
- Positive and negative login scenarios.
- Dashboard widget validation.
- HTML test report generation.

## Installation and Setup

### Clone the repository

```bash
git clone https://github.com/yadavaman-lang/Playwright_Automation_Framework.git
cd Playwright_Automation_Framework
```

### Install dependencies

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
playwright install chromium
```

## Test Execution

Run all tests:

```powershell
pytest
```

Run tests with detailed output:

```powershell
pytest tests -v -s
```

Run OrangeHRM login tests:

```powershell
pytest tests/test_login_orangehrm.py -v -s
```

## HTML Test Reports

```powershell
pytest tests -v -s --html=reports/regression_report.html --self-contained-html
```

Open the report:

```powershell
Start-Process .\reports\regression_report.html
```

## Test Scenarios

| Scenario | Expected Result |
|---|---|
| Valid username and password | Successful login |
| Invalid username | Invalid credentials |
| Invalid password | Invalid credentials |
| Invalid username and password | Invalid credentials |
| Empty username | Required validation |
| Empty password | Required validation |
| Both fields empty | Required validation for both fields |

## Application Under Test

[OrangeHRM Demo](https://opensource-demo.orangehrmlive.com/)

## Author

**Aman Yadav**

QA Automation Engineer | Python | Playwright | Pytest

[GitHub Profile](https://github.com/yadavaman-lang)
