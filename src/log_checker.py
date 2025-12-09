import json
from collections import Counter
import sys
import os

def analyze_log(file_path):
    suspicious_keywords = {
        "failed login": "medium",
        "unauthorized": "high",
        "error": "medium",
        "critical": "high",
        "warning": "low"
    }

    events_found = []
    ip_list = []

    with open(file_path, "r") as f:
        lines = f.readlines()

    for line in lines:
        lower_line = line.lower()
        for keyword, severity in suspicious_keywords.items():
            if keyword in lower_line:
                events_found.append((keyword, severity, line.strip()))

        parts = lower_line.split()
        for p in parts:
            if p.count(".") == 3 and all(x.isdigit() for x in p.split(".")):
                ip_list.append(p)

    ip_counts = Counter(ip_list)
    repeated_ips = [ip for ip, count in ip_counts.items() if count > 2]

    score = 0
    for _, severity, _ in events_found:
        if severity == "low":
            score += 1
        elif severity == "medium":
            score += 3
        elif severity == "high":
            score += 5

    if repeated_ips:
        score += 5

    if score <= 3:
        final_risk = "LOW"
    elif score <= 10:
        final_risk = "MEDIUM"
    else:
        final_risk = "HIGH"

    report = {
        "events_detected": events_found,
        "ips_detected": dict(ip_counts),
        "suspicious_repeated_ips": repeated_ips,
        "risk_score": score,
        "final_risk_rating": final_risk
    }
    return report

def main():
    if len(sys.argv) < 2:
        print("Usage: python log_checker.py ../sample_logs/sample_log.txt")
        sys.exit(1)

    file_path = sys.argv[1]
    if not os.path.exists(file_path):
        print("File not found:", file_path)
        sys.exit(1)

    result = analyze_log(file_path)
    
    # Get the project root directory (parent of src)
    script_dir = os.path.dirname(os.path.abspath(__file__))
    project_root = os.path.dirname(script_dir)
    out_path = os.path.join(project_root, "reports", "report.json")
    
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w") as r:
        json.dump(result, r, indent=4)
    print("Risk Analysis Completed. Final Risk Rating:", result["final_risk_rating"])
    print("Report saved to:", out_path)

if __name__ == "__main__":
    main()
