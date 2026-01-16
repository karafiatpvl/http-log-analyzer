# HTTP Log Analyzer 🛡️

This project provides automated security analysis of web server logs. It is designed to identify suspicious activities such as Brute Force attacks and automated bot patterns.

## Key Features
- **Brute Force Detection:** Automatically identifies IP addresses with more than 3 failed login attempts (HTTP 401).
- **Behavioral Analysis:** Tracks request frequency and attack duration using time-windowing.
- **Bot Detection:** Filters and flags suspicious User-Agents (e.g., curl, python, nmap).
- **Incident Overview:** Provides a clean summary of total requests and traffic distribution per IP.

## Tech Stack
- **Python 3.x**
- **Pandas:** Used for high-performance data manipulation and security analytics.
- **Matplotlib:** (In progress) For generating visual security reports and trend charts.

## Setup and Usage

1. **Install dependencies:**
   ```bash
   pip install pandas


2. **Prepare data:** Place your http_logs.csv file in the project root directory.

3. **Run the analyzer:**
    ```bash
    python analyzer.py