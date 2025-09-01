# Python Backend for AI PDF Chatbot (LangGraph)

## Setup

1. Create a virtual environment and install deps
```bash
cd python-backend
python -m venv .venv
# Windows PowerShell
. .\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

2. Create env
```bash
copy .env.example .env
# fill in OPENAI_API_KEY, SUPABASE_URL, SUPABASE_SERVICE_ROLE_KEY
```

3. Run LangGraph dev server
```bash
langgraph dev
```
Default: http://localhost:2024

The graphs are registered as:
- ingestion_graph -> src/ingestion_graph/graph.py:graph
- retrieval_graph -> src/retrieval_graph/graph.py:graph

Point the Next.js frontend `NEXT_PUBLIC_LANGGRAPH_API_URL` to this server.
