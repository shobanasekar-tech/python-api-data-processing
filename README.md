# python-api-data-processing
Python application demonstrating REST API integration, data validation, transformation, CSV processing and automated testing.

# Python API and Data Processing Application

A personal Python portfolio project demonstrating REST API integration, data validation, transformation, CSV processing, error handling and automated testing.

## Overview

This application retrieves JSON data from a public REST API, validates and transforms the returned records, and exports the processed data into a CSV file.

The project demonstrates foundational software development practices using Python, including modular code organisation, exception handling, logging and unit testing.

## Technologies

* Python 3.10+
* REST APIs
* JSON
* CSV
* Requests
* Pytest
* Git and GitHub

## Application Features

* Retrieves data from a REST API using HTTP GET requests.
* Handles API responses and request errors.
* Validates incoming records.
* Transforms JSON data into a structured format.
* Exports processed records into CSV.
* Includes automated unit tests using Pytest.
* Uses modular Python files to separate application responsibilities.

## Project Structure

```text
python-api-data-processing/
├── README.md
├── requirements.txt
├── .gitignore
├── src/
│   ├── __init__.py
│   ├── api_client.py
│   ├── data_processor.py
│   └── main.py
└── tests/
    └── test_data_processor.py
```

## Setup and Execution

1. Install Python 3.10 or later.
2. Create and activate a virtual environment.
3. Install dependencies using `pip install -r requirements.txt`.
4. Run the application using `python -m src.main`.
5. Run automated tests using `pytest`.

## Project Scope

This is an independent learning and portfolio project. It uses publicly available sample data and does not process clinical, genomic or personal health information.



## Execution Results

The application was successfully executed using Python.

### API Integration
- REST API endpoint: JSONPlaceholder
- HTTP method: GET
- Records retrieved: 100
- Valid records processed: 100
- CSV records exported: 100

### Automated Testing

All four unit tests passed successfully using Pytest.

| Test | Result |
|---|---|
| Valid record transformation | PASSED |
| Missing field validation | PASSED |
| Invalid title validation | PASSED |
| Empty input handling | PASSED |

### Sample Output

The application generates:

`output/processed_records.csv`

The CSV contains the following fields:

- record_id
- owner_id
- title
- title_length

### Development Practices Demonstrated

- Modular Python application design
- REST API integration
- JSON data handling
- Data validation and transformation
- Exception handling and logging
- CSV file processing
- Automated unit testing
- Dependency and virtual environment management

## Application Demonstration

### Successful API Integration and CSV Export

![Application Execution](screenshots/application_execution.png)

### Automated Test Results

![Pytest Results](screenshots/automated_tests.png)


