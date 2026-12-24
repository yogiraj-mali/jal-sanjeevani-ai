from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from datetime import datetime

app = FastAPI(title="Jal-Sanjeevani AI Hydro-Intelligence API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

hydro_logs = []

class ScanPayload(BaseModel):
    district: str
    sensor: str
    value: str
    tds: int
    purity: int

@app.get("/api/health")
def health_check():
    return {"status": "online", "service": "Jal-Sanjeevani AI Backend"}

@app.post("/api/log-scan")
def log_scan(payload: ScanPayload):
    entry = payload.model_dump()
    entry["timestamp"] = datetime.now().isoformat()
    hydro_logs.insert(0, entry)
    return {"saved": True, "total_logs": len(hydro_logs), "entry": entry}

@app.get("/api/logs")
def get_logs():
    return {"logs": hydro_logs[:50]}
