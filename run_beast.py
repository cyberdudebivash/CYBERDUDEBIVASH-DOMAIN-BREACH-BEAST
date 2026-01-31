from fastapi import FastAPI, HTTPException, BackgroundTasks
from fastapi.responses import HTMLResponse, FileResponse
from pydantic import BaseModel
import uvicorn
from celery import Celery
from domain_breach_beast import DomainBreachBeast
from pathlib import Path
import json

app = FastAPI(title="CYBERDUDEBIVASH® DOMAIN-BREACH-BEAST API", version="1.0.0")

# Celery
celery = Celery('tasks', broker='redis://redis:6379/0', backend='redis://redis:6379/0')

class ScanRequest(BaseModel):
    domain: str
    export: str = "json"

@app.post("/scan")
async def scan_domain(request: ScanRequest, background_tasks: BackgroundTasks):
    background_tasks.add_task(background_scan, request.domain)
    return {"status": "Scan started", "domain": request.domain}

@celery.task
def background_scan(domain: str):
    beast = DomainBreachBeast(domain)
    results = beast.scan_domain()
    with open(f"/reports/report_{domain}.json", "w") as f:
        json.dump(results, f, indent=2)
    return results

@app.get("/badge/{domain}", response_class=HTMLResponse)
async def get_badge(domain: str):
    domain = domain.lower()
    report_path = Path(f"/reports/report_{domain}.json")

    if not report_path.exists():
        # Fallback to cached score or default
        score = 0
        color = "#ff0000"
    else:
        with open(report_path, "r") as f:
            data = json.load(f)
        score = data.get("summary", {}).get("beast_score", 0)
        if score >= 80:
            color = "#00ff00"
        elif score >= 50:
            color = "#ffff00"
        else:
            color = "#ff0000"

    svg = f"""
    <svg width="280" height="80" xmlns="http://www.w3.org/2000/svg">
      <rect width="280" height="80" rx="12" fill="#0a0a0a" stroke="#333" stroke-width="2"/>
      <text x="20" y="28" font-family="Arial" font-size="18" fill="#00ffff">DOMAIN BEAST SCORE</text>
      <text x="20" y="55" font-family="Arial" font-size="32" font-weight="bold" fill="{color}">{score}</text>
      <text x="80" y="55" font-family="Arial" font-size="18" fill="#888">/100</text>
      <text x="20" y="72" font-family="Arial" font-size="14" fill="#666">{domain}</text>
      <circle cx="240" cy="40" r="28" fill="#111" stroke="#00ffff" stroke-width="3"/>
      <text x="240" y="48" font-family="Arial" font-size="22" fill="#00ffff" text-anchor="middle">BEAST</text>
    </svg>
    """

    return svg

@app.get("/health")
async def health_check():
    return {"status": "healthy"}

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)