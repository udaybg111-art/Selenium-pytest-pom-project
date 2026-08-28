Selenium Pytest POM Automation Framework

📌 Project Overview

A web automation testing framework built using Selenium WebDriver, Python, Pytest, and the Page Object Model (POM) design pattern.

The framework automates the login functionality of the SauceDemo web application and validates both positive and negative login scenarios.

🛠️ Technologies Used

* Python 3.11
* Selenium WebDriver
* Pytest
* Page Object Model (POM)
* Pytest HTML Reports
* Git & GitHub

📂 Project Structure

```
Selenium-pytest-pom-project/
│
├── pages/
│   ├── __init__.py
│   ├── base_page.py
│   └── login_page.py
│
├── tests/
│   ├── __init__.py
│   ├── conftest.py
│   └── test_login.py
│
├── utils/
│   ├── __init__.py
│   ├── config.py
│   └── test_data.py
│
├── requirements.txt
├── pytest.ini
├── .gitignore
└── README.md
```

🧪 Test Scenarios

The framework covers:

* ✅ Valid login
* ✅ Invalid username and password
* ✅ Locked-out user
* ✅ Empty credentials
* ✅ Parameterized invalid login data

⚙️ Setup

Install the required dependencies:

pip install -r requirements.txt

▶️ Run Tests

Run the complete test suite:

pytest -v

📊 Generate HTML Report

Generate a detailed HTML test report:

pytest -v --html=reports/report.html --self-contained-html

📸 Failure Screenshots

The framework automatically captures a screenshot when a test fails.

Screenshots are saved in the screenshots/ directory.

🎯 Key Features

* Page Object Model architecture
* Reusable BasePage methods
* Explicit waits
* Pytest fixtures
* Parameterized testing
* Separate test data and configuration
* Automatic failure screenshots
* HTML test reporting
* Clean and maintainable test structure

👨‍💻 Author

Uday B G

QA Automation Testing Portfolio Project