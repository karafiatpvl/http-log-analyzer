# HTTP Log Analyzer

A security-focused data analysis project that simulates real-world Security Data Analyst workflows by detecting suspicious behavior patterns in web server logs.

---

## Project Goal

The goal of this project is to **identify potential security incidents** by analyzing HTTP access logs and correlating events over time to detect abnormal behavior such as brute-force attacks and automated scanning activity.

---

## 🔍 What This Project Detects

### Brute Force & Credential Abuse

* Identifies IP addresses with repeated failed authentication attempts (HTTP 401)
* Correlates failures by **IP, time window, and frequency**
* Flags suspicious sources exceeding defined thresholds

### Behavioral & Time-Based Analysis

* Measures attack duration (first vs last attempt)
* Detects high-frequency request patterns
* Differentiates between user error and automated attacks

### Bot & Automation Detection

* Analyzes User-Agent strings
* Flags common automated tools (curl, python, scanners)

---

## Analytical Workflow

1. Ingest raw HTTP log data
2. Normalize timestamps and fields
3. Identify suspicious patterns (failed logins, request bursts)
4. Correlate events over time
5. Assess potential impact
6. Produce a security-oriented summary

---

## Tech Stack

* **Python 3**
* **Pandas** – data aggregation, correlation, time-series analysis
* **Matplotlib** *(planned)* – visual attack timelines and reports

---

## Usage

```bash
pip install pandas
python analyzer_http_logs.py
```

Place `http_logs.csv` in the project root directory before execution.

---

## Future Improvements

* Visualization of attack timelines
* Integration with SIEM-like datasets
* Alert severity scoring
* Export to incident reports

---