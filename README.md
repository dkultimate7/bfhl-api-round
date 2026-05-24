# BFHL API Round

This repository contains an automated API workflow script built with Python's `requests` library.

## Overview

The `generate_webhook.py` script demonstrates an automated workflow consisting of two main steps:

### 1. Webhook Generation
The script sends an initial POST request to the API with user details (Name, Registration Number, and Email). The API validates these details and returns a unique `webhook` URL and an `accessToken` for authentication.

### 2. SQL Query Submission
Using the generated credentials, the script constructs an SQL query to retrieve specific employee and payment information. It then automatically submits this SQL query to the newly generated webhook URL, passing the `accessToken` in the `Authorization` header.

## Technologies Used
* **Python**: Core programming language used for scripting.
* **Requests**: Python library used for making HTTP POST requests to the APIs and handling JSON responses.
* **SQL**: Used within the script for the data retrieval query.

## Workflow Execution
To run the workflow:
```bash
python generate_webhook.py
```
This will output the status of the initial webhook generation, followed by the submission status of the SQL query.
