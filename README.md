# 📊 Database Integrity & SQL Validation Suite

## 📝 Project Overview
The **Data Validation & SQL Testing Suite** is an automated Quality Assurance framework designed to audit database integrity. Leveraging Python and Pandas, this project simulates a Data QA / ETL validation pipeline, automatically querying SQL databases to detect anomalies, enforce business rules, and prevent data corruption.

## 🎯 Validation Scenarios (Business Rules)
This suite executes automated data audits focusing on the following critical scenarios:
* **Negative Amount Detection:** Enforces strict business logic by identifying invalid negative balances or transaction amounts.
* **Duplicate Record Identification:** Validates dataset uniqueness to prevent critical issues such as double-charging or redundant processing.
* **Referential Integrity (ID Consistency):** Ensures that all transactional records map correctly to existing and valid user IDs, preventing orphaned data.

## 🛠️ Tech Stack
* **Language:** Python 3
* **Data Analysis:** Pandas (DataFrame manipulation and aggregation)
* **Database Engine:** SQLite (Relational Database simulation)
* **Testing Framework:** Pytest (Assertion and execution management)

## 📁 Project Structure
```text
sql-validation-suite/
├── scripts/
│   └── db_manager.py      # Generates the SQLite database and mock data with intentional bugs
├── tests/
│   └── test_data_qa.py    # Pytest execution file containing the Pandas/SQL validation logic
├── requirements.txt       # Python dependencies
└── README.md
```

🚀 Getting Started
Prerequisites
Python 3.8+ installed on your system.

Installation & Execution
Clone the repository and navigate to the project directory:

```Bash
git clone [https://github.com/IvanCGCA/data-validation-testing.git](https://github.com/IvanCGCA/data-validation-testing.git)
cd data-validation-testing
```

Set up the virtual environment and install dependencies:

```Bash
python -m venv venv
# On Windows: .\venv\Scripts\activate
# On Mac/Linux: source venv/bin/activate

pip install pandas pytest
```

Generate the Test Database:

Run the setup script to create the local SQLite database and populate it with the mock data (which includes intentional anomalies for the tests to catch):

```Bash
python scripts/db_manager.py
```

Execute the Data Audit (QA Suite):

Run the automated tests using Pytest with verbose output to see the validation results:

```Bash
pytest -v tests/test_data_qa.py
```

Linkedin: www.linkedin.com/in/ivan-vega-porras


Data QA Engineered by Iván Vega Porras
