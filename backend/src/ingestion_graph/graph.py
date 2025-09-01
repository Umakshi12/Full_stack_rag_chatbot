from __future__ import annotations
import json
from typing import Any, Dict
from langgraph.graph import StateGraph, START, END
from langchain_core.documents import Document
from ..shared.retrieval import make_retriever
from .state import IndexState
from .configuration import ensure_index_configuration


async def ingest_docs(state: IndexState, config: Dict[str, Any] | None = None) -> Dict[str, Any]:
	if config is None:
		raise RuntimeError("Configuration required to run ingest_docs.")

	configuration = ensure_index_configuration(config)
	docs = state.docs

	if not docs or len(docs) == 0:
		if configuration.use_sample_docs:
			with open(configuration.docs_file, "r", encoding="utf-8") as f:
				serialized = json.load(f)
			docs_list = []
			for d in serialized:
				docs_list.append(Document(page_content=d.get("pageContent", ""), metadata=d.get("metadata", {})))
			state.reduce_docs(docs_list)
		else:
			raise RuntimeError("No sample documents to index.")

	retriever = await make_retriever(config)
	vectorstore = getattr(retriever, "vectorstore", None)
	if vectorstore is None:
		raise RuntimeError("Retriever does not expose vectorstore; cannot add documents.")
	# Use sync add to avoid relying on async variant availability
	vectorstore.add_documents(state.docs)

	return {"docs": "delete"}


builder = StateGraph(IndexState)

builder.add_node("ingestDocs", ingest_docs)

builder.add_edge(START, "ingestDocs")

builder.add_edge("ingestDocs", END)

ingestion_graph = builder.compile()
