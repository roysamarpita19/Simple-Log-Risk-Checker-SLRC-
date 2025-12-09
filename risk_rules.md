# Risk Rules Used in Log Checker

This project uses basic keyword-based rules:

1. HIGH Risk Indicators
   - "unauthorized"
   - "critical"
   - Repeated IP address accessing multiple times

2. MEDIUM Risk Indicators
   - "failed login"
   - "error"

3. LOW Risk Indicators
   - "warning"

Risk Score Logic:
- Low = +1
- Medium = +3
- High = +5
- Repeated IP = +5

Final Risk Rating:
- 0–3 => LOW
- 4–10 => MEDIUM
- 11+ => HIGH
