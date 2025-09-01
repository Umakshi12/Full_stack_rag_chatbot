from __future__ import annotations
import os
from typing import AsyncGenerator
from fastapi import FastAPI, UploadFile, File, Form, HTTPException
from fastapi.responses import HTMLResponse, StreamingResponse, JSONResponse
from jinja2 import Environment, FileSystemLoader, select_autoescape
from langchain_core.documents import Document
from dotenv import load_dotenv

# Use the python-backend graphs in-process
import sys
from pathlib import Path
BACKEND_SRC = str(Path(__file__).resolve().parents[2] / "python-backend" / "src")
if BACKEND_SRC not in sys.path:
	sys.path.insert(0, BACKEND_SRC)

from backend.src.ingestion_graph.graph import ingestion_graph
from backend.src.retrieval_graph.graph import retrieval_graph 

load_dotenv()
app = FastAPI(title="AI PDF Chatbot (Python Frontend)")

TEMPLATES_DIR = Path(__file__).resolve().parent / "templates"
env = Environment(loader=FileSystemLoader(TEMPLATES_DIR), autoescape=select_autoescape())


@app.get("/", response_class=HTMLResponse)
async def index():
	tpl = env.get_template("index.html")
	return tpl.render(api_url="/")


@app.post("/api/ingest")
async def ingest(files: list[UploadFile] = File(...)):
	if not files:
		raise HTTPException(status_code=400, detail="No files provided")
	# Convert PDFs to Documents using pdfminer (very basic)
	docs: list[Document] = []
	for f in files:
		if not f.filename.lower().endswith(".pdf"):
			raise HTTPException(status_code=400, detail="Only PDF files are allowed")
		content = await f.read()
		try:
			text = content.decode("utf-8", errors="ignore")  # naive; replace with proper PDF parsing
		except Exception:
			text = ""
		if not text:
			# Fallback: store filename metadata only
			docs.append(Document(page_content=f"Uploaded file: {f.filename}", metadata={"source": f.filename}))
		else:
			docs.append(Document(page_content=text[:20000], metadata={"source": f.filename}))

	# Run ingestion graph
	await ingestion_graph.ainvoke({"docs": docs}, config={"configurable": {"retrieverProvider": "supabase"}})
	return JSONResponse({"message": "Documents ingested"})


@app.post("/api/chat")
async def chat(message: str = Form(...)):
	if not message:
		raise HTTPException(status_code=400, detail="Message is required")

	async def event_stream() -> AsyncGenerator[bytes, None]:
		config = {
			"configurable": {
				# "queryModel": os.getenv("DEMO_QUERY_MODEL", "openai/gpt-4o-mini"),
				"queryModel":os.getenv("DEMO_QUERY_MODEL","Ollama/gemma3:1b"),
				"retrieverProvider": os.getenv("DEMO_RETRIEVER_PROVIDER", "supabase"),
				"k": int(os.getenv("DEMO_K", "5")),
			}
		}
		async for event in retrieval_graph.astream_events({"messages": [], "query": message}, config=config, version="v2"):
			data = {k: v for k, v in event.items() if k in ("event", "name", "data")}
			yield f"data: {data}\n\n".encode("utf-8")

	return StreamingResponse(event_stream(), media_type="text/event-stream")
