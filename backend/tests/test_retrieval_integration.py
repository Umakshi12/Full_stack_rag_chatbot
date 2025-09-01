import os
import pytest
from langchain_core.documents import Document
from supabase import create_client
# from langchain_openai import OpenAIEmbeddings
from langchain_community.embeddings import HuggingFaceBgeEmbeddings
from langchain_community.vectorstores import SupabaseVectorStore
from src.retrieval_graph.graph import graph


required_env = ["OPENAI_API_KEY", "SUPABASE_URL", "SUPABASE_SERVICE_ROLE_KEY"]


def has_env():
	return all(os.getenv(k) for k in required_env)


@pytest.mark.skipif(not has_env(), reason="Missing required env vars")
@pytest.mark.anyio
async def test_direct_answer_path():
	result = await graph.ainvoke({"messages": [], "query": "What is 2+2?"})
	assert "messages" in result
	assert len(result["messages"]) >= 1
	assert str(result["messages"][0].content)


@pytest.mark.skipif(not has_env(), reason="Missing required env vars")
@pytest.mark.anyio
async def test_retrieval_path_project_and_security_details():
	url = os.environ["SUPABASE_URL"]
	key = os.environ["SUPABASE_SERVICE_ROLE_KEY"]
	sb = create_client(url, key)
	# embeddings = OpenAIEmbeddings(model="text-embedding-3-small")
	embeddings = HuggingFaceBgeEmbeddings(model_name = "sentence-transformers/all-MiniLM-L6-v2")
	vs = SupabaseVectorStore(client=sb, embedding=embeddings, table_name="documents", query_name="match_documents")
	# cleanup
	await sb.from_("documents").delete().eq("metadata->>source", "test").execute()
	# add docs
	test_docs = [
		Document(page_content="Project XYZ-123 budget is $2.5M. Project lead is Dr. Sarah Chen.", metadata={"source": "test", "topic": "project_report", "id": "test_xyz123"}),
		Document(page_content="Q1 2024 audit: 17 low-priority and 3 medium-priority issues. Fixes by Michael Rodriguez.", metadata={"source": "test", "topic": "security_audit", "id": "test_audit_q1_2024"}),
	]
	await vs.aadd_documents(test_docs)

	# query project details
	result1 = await graph.ainvoke({"messages": [], "query": "What is the budget for Project XYZ-123 and who is the project lead?"})
	msg_text1 = str(result1["messages"][0].content)
	assert "$2.5M" in msg_text1
	assert "Sarah" in msg_text1 or "Chen" in msg_text1

	# query security details
	result2 = await graph.ainvoke({"messages": [], "query": "How many security vulnerabilities in Q1 2024 and who implemented the fixes?"})
	msg_text2 = str(result2["messages"][0].content)
	assert "17" in msg_text2
	assert "3" in msg_text2
	assert "Michael" in msg_text2 or "Rodriguez" in msg_text2

	# cleanup
	await sb.from_("documents").delete().eq("metadata->>source", "test").execute()
