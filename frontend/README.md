# Python Frontend (FastAPI)

This is a minimal Python frontend that:
- Uploads PDFs and ingests them using the Python LangGraph ingestion graph
- Streams chat responses from the retrieval graph via SSE

## Setup
```powershell
cd python-frontend
python -m venv .venv
. .\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

Ensure your backend (python-backend) has the required env vars (OPENAI_API_KEY, and Supabase if you need retrieval).

## Run
```powershell
uvicorn app.main:app --reload --port 3000
```
Open http://localhost:3000 and use the UI.
