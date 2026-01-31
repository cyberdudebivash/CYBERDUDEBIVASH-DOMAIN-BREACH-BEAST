"""
CYBERDUDEBIVASH® DOMAIN-BREACH-BEAST – Core Engine
Domain-wide breach & credential leak scanner with AI risk scoring & remediation

Version: 1.0.0 (Production Ready – Enterprise Grade)
License: CYBERDUDEBIVASH ENTERPRISE LICENSE – Paid Only

Copyright © 2026 CyberDudeBivash Pvt. Ltd. – Bhubaneswar, Odisha, India
"""

import logging
import re
from typing import Dict, List
from datetime import datetime
import requests
from rich.console import Console
from rich.table import Table
from rich.progress import track
from .breach_api import check_domain_breaches, check_email_breaches
from .ai_risk import ai_risk_score, ai_remediation_suggest
from .report import generate_json_report, generate_csv_report

logger = logging.getLogger("domain-breach-beast")
console = Console()

class DomainBreachBeast:
    def __init__(self, domain: str, hibp_key: str = None):
        self.domain = domain.lower()
        self.hibp_key = hibp_key
        self.results = {
            "domain": self.domain,
            "timestamp": datetime.utcnow().isoformat(),
            "leaked_emails": [],
            "breaches": [],
            "risk_scores": {},
            "summary": {}
        }

    def scan_domain(self):
        """Main domain-wide scan engine"""
        console.print(f"[bold cyan]Unleashing the Beast on:[/] {self.domain}")

        # Step 1: Domain-wide breach check
        leaked_emails = check_domain_breaches(self.domain, self.hibp_key)
        self.results["leaked_emails"] = leaked_emails

        if not leaked_emails:
            console.print("[green]No leaked emails found for domain.[/]")
            return self.results

        # Step 2: Deep per-email breach scan
        for email in track(leaked_emails, description="Devouring emails..."):
            breaches = check_email_breaches(email, self.hibp_key)
            if breaches:
                self.results["breaches"].append({
                    "email": email,
                    "breaches": breaches,
                    "count": len(breaches)
                })

        # Step 3: AI risk scoring & remediation (if enabled)
        if CONFIG.get("ai_api_key"):
            for entry in self.results["breaches"]:
                email = entry["email"]
                breaches = entry["breaches"]
                score, explanation = ai_risk_score(email, breaches)
                entry["ai_risk_score"] = score
                entry["ai_explanation"] = explanation
                entry["ai_remediation"] = ai_remediation_suggest(email, breaches)

        # Step 4: Summary stats
        total_leaked = len(self.results["leaked_emails"])
        total_breaches = sum(e["count"] for e in self.results["breaches"])
        high_risk = sum(1 for e in self.results["breaches"] if e.get("ai_risk_score", 0) >= 70)

        self.results["summary"] = {
            "total_leaked_emails": total_leaked,
            "total_breaches": total_breaches,
            "high_risk_emails": high_risk,
            "beast_score": max(0, 100 - (high_risk * 10))  # Viral score
        }

        return self.results

    def print_summary(self):
        summary = self.results["summary"]
        table = Table(title=f"DOMAIN-BREACH-BEAST Report – {self.domain}")
        table.add_column("Metric", style="cyan")
        table.add_column("Value", style="magenta")

        table.add_row("Total Leaked Emails", str(summary["total_leaked_emails"]))
        table.add_row("Total Breaches Found", str(summary["total_breaches"]))
        table.add_row("High-Risk Emails (AI ≥70)", str(summary["high_risk_emails"]))
        table.add_row("Domain Beast Score", f"[bold]{summary['beast_score']}/100[/bold]")

        rprint(table)

        if self.results["breaches"]:
            breach_table = Table(title="High-Risk Emails")
            breach_table.add_column("Email", style="red")
            breach_table.add_column("Breach Count", style="magenta")
            breach_table.add_column("Risk Score", style="bold red")
            breach_table.add_column("Remediation", style="yellow")

            for entry in self.results["breaches"]:
                if entry.get("ai_risk_score", 0) >= 40:
                    breach_table.add_row(
                        entry["email"],
                        str(entry["count"]),
                        str(entry.get("ai_risk_score", "N/A")),
                        entry.get("ai_remediation", "N/A")[:60] + "..."
                    )

            rprint(breach_table)

    def export_report(self, format: str = "json"):
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        path = f"report_{self.domain}_{timestamp}.{format}"
        if format == "json":
            generate_json_report(self.results, path)
        elif format == "csv":
            generate_csv_report(self.results, path)
        console.print(f"[green]Report exported:[/] {path}")