"""
CYBERDUDEBIVASH® DOMAIN-BREACH-BEAST – Report Generation
JSON, CSV export utilities

Version: 1.0.0
"""

import csv
import json
from datetime import datetime
from pathlib import Path
from typing import Dict, List  # ← THIS LINE FIXES THE ERROR

def generate_json_report(results: Dict, path: str):
    """Export full scan results as JSON"""
    with open(path, 'w', encoding='utf-8') as f:
        json.dump(results, f, indent=2, ensure_ascii=False)
    print(f"[green]JSON report saved:[/] {path}")

def generate_csv_report(results: Dict, path: str):
    """Export high-risk summary as CSV"""
    with open(path, 'w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerow(["Email", "Breach Count", "Risk Score", "Top Breach"])
        for entry in results.get("breaches", []):
            writer.writerow([
                entry["email"],
                entry["count"],
                entry.get("ai_risk_score", "N/A"),
                entry["breaches"][0]["Name"] if entry["breaches"] else "None"
            ])
    print(f"[green]CSV report saved:[/] {path}")