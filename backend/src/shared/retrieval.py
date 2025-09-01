from __future__ import annotations
import os
from typing import Any, Dict
# from langchain_openai import OpenAIEmbeddings
from langchain_community.embeddings import HuggingFaceBgeEmbeddings
from langchain_community.vectorstores import SupabaseVectorStore
from supabase import create_client
from .configuration import BaseConfiguration, ensure_base_configuration


async def make_supabase_retriever(configuration: BaseConfiguration):
	url = os.getenv("SUPABASE_URL")
	key = os.getenv("SUPABASE_SERVICE_ROLE_KEY")
	if not url or not key:
		raise RuntimeError("SUPABASE_URL or SUPABASE_SERVICE_ROLE_KEY not set")

	# embeddings = OpenAIEmbeddings(model="text-embedding-3-small")
	embeddings = HuggingFaceBgeEmbeddings(model_name = "sentence-transformers/all-MiniLM-L6-v2")
	supabase_client = create_client(url, key)
	# Python API signature: SupabaseVectorStore(client=..., embedding=..., table_name=..., query_name=...)
	vector_store = SupabaseVectorStore(
		client=supabase_client,
		embedding=embeddings,
		table_name="documents",
		query_name="match_documents",
	)
	return vector_store.as_retriever(
		search_kwargs={
			"k": configuration.k,
			"filter": configuration.filter_kwargs or {},
		}
	)


def make_retriever(config: Dict[str, Any] | None):
	configuration = ensure_base_configuration((config or {}).get("configurable"))
	if configuration.retriever_provider == "supabase":
		return make_supabase_retriever(configuration)
	raise RuntimeError(f"Unsupported retriever provider: {configuration.retriever_provider}")
