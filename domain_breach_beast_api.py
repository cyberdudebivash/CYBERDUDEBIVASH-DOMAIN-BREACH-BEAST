from fastapi import FastAPI, HTTPException, BackgroundTasks
from fastapi.responses import HTMLResponse
from pydantic import BaseModel
import uvicorn
from utils.core import DomainBreachBeast
from typing import Dict, List

app = FastAPI(title="CYBERDUDEBIVASH® DOMAIN-BREACH-BEAST API", version="1.0.0")

class ScanRequest(BaseModel):
    domain: str
    export: str = "json"

@app.post("/scan")
async def scan_domain(request: ScanRequest, background_tasks: BackgroundTasks):
    background_tasks.add_task(lambda: DomainBreachBeast(request.domain).scan_domain())
    return {"status": "Scan started", "domain": request.domain}

@app.get("/badge/{domain}", response_class=HTMLResponse)
async def get_badge(domain: str):
    beast = DomainBreachBeast(domain)
    beast.scan_domain()
    score = beast.results["summary"].get("beast_score", 0)

    color = "#00ff00" if score >= 80 else "#ffff00" if score >= 50 else "#ff0000"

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