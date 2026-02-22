<h1 align="center">Insider One Hiring Flow Automation</h1>

<p align="center">
Selenium Test Automation using Page Object Model
</p>

---

## Project Overview

This repository contains a Selenium automation test for the Insider One hiring flow.

The implementation follows Page Object Model (POM) principles and does not use any BDD framework.

---

## Test Scope

The automated test covers the following steps:

1. Navigate to https://insiderone.com and verify homepage.
2. Click "We’re hiring" and verify Careers page.
3. Verify that "Explore open roles" button is visible.
4. Click "Explore open roles".
5. Verify Software Development section.
6. Click "Open Positions" under Software Development.
7. On the Lever jobs page:
   - Select Location = Istanbul, Turkiye
   - Select Team = Quality Assurance
   - Verify job list is displayed
   - Verify each job contains:
     - Quality Assurance in position/team
     - Istanbul, Turkiye in location
8. For each job listing:
   - Click Apply
   - Click "Apply for this job"
   - Verify Lever Application Form page
   - Confirm "Submit your application" text is visible

---

## Tech Stack

- Python  
- Selenium WebDriver  
- PyTest  
- Page Object Model (POM)

---

## Project Structure
```
DENIZARDA_KUCUK.QA
│
├── pages
│ ├── base_page.py
│ ├── home_page.py
│ ├── careers_page.py
│ ├── open_roles_page.py
│ └── jobs_page.py
│
├── tests
│ └── test_insider.py
│
├── utils
│ └── logger.py
│
├── screenshots
├── conftest.py
├── pytest.ini
└── requirements.txt
```


---

## Setup and Run

Create virtual environment:

```
python -m venv .venv
```


Activate (PowerShell):
```
.venv\Scripts\Activate
```

Install dependencies:
```
pip install -r requirements.txt
```

Run the test:
```
pytest -v -s
```
---

Screenshot on Failure

If any test step fails, a screenshot is automatically captured and saved under: screenshots/

<br>

<p align="center">
Developed by <b>Deniz Arda Küçük</b>
</p>
