from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from datetime import datetime, timezone
import os

app = FastAPI(title="TRANSFORM-AI API", version="1.0.0")
app.add_middleware(CORSMiddleware, allow_origins=os.getenv("CORS_ORIGINS","http://localhost:5173").split(","), allow_methods=["*"], allow_headers=["*"])

class Reading(BaseModel):
    t1_load: float = 95
    t2_load: float = 40
    t1_temp: float = 65
    t2_temp: float = 55
    t1_voltage: float = 230
    t2_voltage: float = 230
    failed: str | None = None

def detect(r: Reading):
    faults=[]
    for name, load, temp, voltage in [("T1",r.t1_load,r.t1_temp,r.t1_voltage),("T2",r.t2_load,r.t2_temp,r.t2_voltage)]:
        if r.failed == name: faults.append({"transformer":name,"fault":"Transformer failure","severity":"critical","reason":"Failure scenario selected"})
        if load > 100: faults.append({"transformer":name,"fault":"Overload","severity":"critical","reason":f"Load {load:.1f} kVA exceeds 100 kVA demo capacity"})
        if temp > 85: faults.append({"transformer":name,"fault":"Overheating","severity":"high","reason":f"Temperature {temp:.1f}°C exceeds demo threshold 85°C"})
        if voltage < 207: faults.append({"transformer":name,"fault":"Low voltage","severity":"high","reason":f"Voltage {voltage:.1f} V is below demo threshold 207 V"})
    return faults

@app.get("/api/health")
def health(): return {"status":"ok","service":"TRANSFORM-AI simulation API"}

@app.post("/api/detect")
def fault_detection(r: Reading):
    return {"timestamp":datetime.now(timezone.utc).isoformat(),"faults":detect(r)}

@app.post("/api/recover")
def recover(r: Reading):
    before={"T1":r.t1_load,"T2":r.t2_load}
    # Deterministic demo: transfer up to 20 kVA from T1 to T2, only if T2 has capacity.
    if r.failed == "T2":
        return {"success":False,"reason":"T2 is marked failed; no transfer to failed transformer permitted.","before":before,"after":before}
    transfer=min(20.0,max(0.0,r.t1_load),max(0.0,100.0-r.t2_load))
    if transfer <= 0:
        return {"success":False,"reason":"Insufficient receiving capacity or no transferable T1 load.","before":before,"after":before}
    after={"T1":round(r.t1_load-transfer,2),"T2":round(r.t2_load+transfer,2)}
    return {"success":True,"transferred_kva":round(transfer,2),"reason":"Capacity check passed for this simulation.","before":before,"after":after}

@app.post("/api/ai/analyze")
def analyze(r: Reading):
    faults=detect(r)
    key=os.getenv("GEMINI_API_KEY")
    # Safe fallback keeps the prototype usable without an AI key.
    if not key:
        summary="AI provider is not configured. This deterministic fallback is advisory and based only on simulated readings."
        advice=["Review the displayed synthetic readings and selected scenario.","Inspect the simulated fault and event log.","Do not use this prototype to control real equipment."]
        return {"provider":"fallback","faults":faults,"explanation":summary,"possible_causes":["Scenario-generated abnormal reading (possibility only)."],"risk":"Simulated abnormal conditions may indicate reduced operating margin in this model.","inspection_steps":advice,"advisory":True}
    # Add a provider-specific server-side integration here; never expose the key to the browser.
    return {"provider":"configured-not-integrated","faults":faults,"explanation":"An AI key is present, but provider integration must be configured server-side.","possible_causes":[],"risk":"Simulation-only assessment.","inspection_steps":["Review synthetic readings and logs."],"advisory":True}
