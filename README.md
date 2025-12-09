# Simple Log Risk Checker (SLRC)

A beginner-friendly cyber security project that analyzes log files and identifies potential risk indicators using simple keyword rules and IP repetition checks.

## Features
- Detect failed login attempts
- Identify unauthorized access patterns
- Extract and count IP addresses
- Highlight repeated suspicious IPs
- Calculate a final risk score (Low/Medium/High)
- Generate a JSON report

## Why This Project?
This aligns well with Digital Risk, IT Audits, and basic ITGC concepts.
It demonstrates:
- Log analysis
- Risk identification
- Rule-based scoring
- Security awareness

## How to Run

### Step 1: Clone the Repository
```bash
git clone https://github.com/roysamarpita19/simple-log-risk-checker.git
```

### Step 2: Navigate to Project Directory
```bash
cd simple-log-risk-checker
```

### Step 3: Create Virtual Environment
```bash
python -m venv venv
```

### Step 4: Activate Virtual Environment
**Windows:**
```bash
venv\Scripts\activate
```

**Mac/Linux:**
```bash
source venv/bin/activate
```

### Step 5: Run the Log Checker
```bash
python src/log_checker.py sample_logs/sample_log.txt
```

### Step 6: View the Report
The report will be saved in `reports/report.json`

## Folder Structure
See project structure in repository.

## Output
A JSON report is generated in
`reports/report.json`

## Skills Demonstrated
- Python basics
- Risk scoring logic
- Understanding of suspicious events
- Simple cyber security analysis
