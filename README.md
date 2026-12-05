# TRANSFORM-AI

Software-only transformer failure detection and automatic recovery simulation. No hardware connectivity or real electrical control is implemented.

## Features
- Two synthetic transformers (100 kVA each; initial loads 95 and 40 kVA)
- Scenario buttons, deterministic demo fault detection, and capacity-checked 20 kVA transfer
- AI analysis endpoint with safe fallback when no provider key is configured
- Dashboard, logs, and basic performance indicators

## Architecture
```mermaid
flowchart LR
 UI[React + TypeScript dashboard] --> API[FastAPI backend]
 API --> SIM[Synthetic simulation]
 API --> FD[Deterministic fault rules]
 API --> REC[Capacity-checked recovery simulation]
 API --> AI[Advisory AI endpoint / fallback]
```

## Run locally
### Backend
```bash
cd backend
python -m venv .venv
# Windows: .venv\\Scripts\\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload --port 8000
```
### Frontend
```bash
cd frontend
npm install
npm run dev
```
Open the Vite URL (usually http://localhost:5173). Set `VITE_API_URL` if the API is not at http://localhost:8000.

## Environment and deployment
Copy `backend/.env.example` to `backend/.env` and configure secrets on the hosting provider, never in frontend code. `GEMINI_API_KEY` is reserved for server-side provider integration; this starter returns an explicit fallback until that integration is configured. Deploy the frontend as a static Vite site and backend as a small Python web service; configure `CORS_ORIGINS` and `VITE_API_URL` for the deployed domains. No database is required for this lightweight prototype; logs are session-local.

## Safety, reliability, cost
All readings are synthetic. Thresholds are configurable demo values, not universal standards. Recovery is deterministic and independent of AI. AI output is advisory and cannot authorize or execute recovery. Core simulation works without AI credentials. A small web service and static hosting minimize infrastructure cost; scale backend replicas if concurrent demo traffic grows.

## Evaluation and limitations
The evaluation page currently marks cases Not Tested rather than fabricating scores. Run and document each case before assigning rubric marks. This starter is a functional foundation, not a validated electrical engineering tool; it does not connect to equipment and must not be used for operational decisions.
