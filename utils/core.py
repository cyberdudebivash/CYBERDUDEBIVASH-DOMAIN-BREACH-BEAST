from datetime import datetime
from rich.console import Console
from rich.table import Table
from rich.progress import track
from typing import Dict, List
from .breach_api import check_domain_breaches, check_email_breaches
from .ai_risk import ai_risk_score, ai_remediation_suggest
from .report import generate_json_report, generate_csv_report

console = Console()

class DomainBreachBeast:
    def __init__(self, domain: str):
        self.domain = domain.lower()
        self.results = {
            "domain": self.domain,
            "timestamp": datetime.utcnow().isoformat(),
            "leaked_emails": [],
            "breaches": [],
            "risk_scores": {},
            "summary": {}
        }

    def scan_domain(self):
        console.print(f"[bold cyan]Unleashing the Beast on:[/] {self.domain}")

        leaked_emails = check_domain_breaches(self.domain)
        self.results["leaked_emails"] = leaked_emails

        if not leaked_emails:
            console.print("[yellow]No leaked emails found for domain.[/]")
            console.print("[yellow]Note: Domain-wide search requires paid HIBP Enterprise API key.[/]")
            console.print("[yellow]Free tier only supports single-email checks.[/]")
            console.print("[yellow]Get key: https://haveibeenpwned.com/API/Key[/yellow]")
            return self.results

        for email in track(leaked_emails, description="Scanning emails..."):
            breaches = check_email_breaches(email)
            if breaches:
                self.results["breaches"].append({
                    "email": email,
                    "breaches": breaches,
                    "count": len(breaches)
                })

        # AI scoring
        for entry in self.results["breaches"]:
            score, explanation = ai_risk_score(entry["email"], entry["breaches"])
            entry["ai_risk_score"] = score
            entry["ai_explanation"] = explanation
            entry["ai_remediation"] = ai_remediation_suggest(entry["email"], entry["breaches"])

        total_leaked = len(self.results["leaked_emails"])
        total_breaches = sum(e["count"] for e in self.results["breaches"])
        high_risk = sum(1 for e in self.results["breaches"] if e.get("ai_risk_score", 0) >= 70)

        self.results["summary"] = {
            "total_leaked_emails": total_leaked,
            "total_breaches": total_breaches,
            "high_risk_emails": high_risk,
            "beast_score": max(0, 100 - (high_risk * 10))
        }
        return self.results

    def print_summary(self):
        summary = self.results.get("summary", {})
        if not summary:
            console.print("[yellow]No summary available – scan returned no results.[/]")
            return

        table = Table(title=f"DOMAIN-BREACH-BEAST Report – {self.domain}")
        table.add_column("Metric", style="cyan")
        table.add_column("Value", style="magenta")

        table.add_row("Total Leaked Emails", str(summary.get("total_leaked_emails", 0)))
        table.add_row("Total Breaches Found", str(summary.get("total_breaches", 0)))
        table.add_row("High-Risk Emails", str(summary.get("high_risk_emails", 0)))
        table.add_row("Domain Beast Score", f"[bold]{summary.get('beast_score', 'N/A')}/100[/bold]")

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