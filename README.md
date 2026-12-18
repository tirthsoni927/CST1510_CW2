
# GitHub Repository Analytics Dashboard

A Python and Streamlit application for exploring, analysing and managing GitHub repository data.

## About

This project was developed for CST1510 Coursework 2 at Middlesex University. It collects repository data from the Python organisation using the GitHub REST API and provides an interactive interface for exploring repository statistics.

## Features

- User registration and secure login
- Password hashing using bcrypt
- SQLite database integration
- Data searching and sorting
- Interactive dashboard with statistics and charts
- Add, edit and delete records
- External data collection using the GitHub REST API
- Eight automated tests using pytest

## Tech Stack

| Area | Technology |
|---|---|
| Programming language | Python 3.15 |
| Web application | Streamlit |
| Database | SQLite |
| Security | bcrypt |
| Data processing | pandas |
| API requests | requests |
| Testing | pytest |
| Version control | Git and GitHub |

## Getting Started

### Prerequisites

- Python
- Git

### Installation

```powershell
git clone https://github.com/tirthsoni927/CST1510_CW2.git
cd CST1510_CW2
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

### Load the data

```powershell
python fetch_data.py
python load_data.py
```

### Run the application

```powershell
streamlit run main.py
```

## Usage

1. Register a new account.
2. Log in using your username and password.
3. Open the Data page to search and sort repository records.
4. Open the Dashboard page to view statistics and charts.
5. Open the Manage page to add, edit or delete records.
6. Log out when finished.

## Data Source

The application uses the GitHub REST API:

https://api.github.com/orgs/python/repos

The dataset contains the following fields:

- Repository name
- Programming language
- Stargazers count
- Forks count
- Open issues count
- Repository size
- Creation date

Records with missing programming language values are removed during data cleaning.

## Project Structure

```text
CST1510_CW2/
    app_model/
        __init__.py
        db.py
        schema.py
        users.py
        records.py
        session.py
    DATA/
        raw.csv
        app.db
    pages/
        1_data.py
        2_Dashboard.py
        3_Manage.py
    tests/
        test_users.py
        test_records.py
    main.py
    fetch_data.py
    load_data.py
    requirements.txt
    .gitignore
    README.md
```

The SQLite database is generated locally and excluded from GitHub.

## Security

- Passwords are hashed and salted using bcrypt.
- SQL values are passed using parameterised queries.
- Dynamic database column names are validated.
- Protected pages require an authenticated session.
- Private database files and sensitive configuration files are excluded through .gitignore.

## Testing

Run the automated tests using:

```powershell
python -m pytest -v
```

| Test | Result |
|---|---|
| Valid registration | Passed |
| Duplicate registration | Passed |
| Short password rejection | Passed |
| Correct login | Passed |
| Incorrect password rejection | Passed |
| Add record | Passed |
| Update record | Passed |
| Delete record | Passed |

All eight tests passed in 3.21 seconds. Temporary databases are used to avoid modifying the original application database.

## Author

Tirth Soni

Student ID: M01077095

GitHub: https://github.com/tirthsoni927

Developed for CST1510 at Middlesex University.

## Acknowledgements

- GitHub REST API for repository data.
- CST1510 teaching materials and practical lab instructions.
- Streamlit, pandas, requests, bcrypt and pytest documentation.
- ChatGPT was used to assist with debugging, automated testing, explanations and documentation.
