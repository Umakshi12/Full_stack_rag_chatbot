from src.retrieval_graph.prompts import ROUTER_SYSTEM_PROMPT, RESPONSE_SYSTEM_PROMPT
import pytest
import anyio


@pytest.mark.anyio
async def test_router_prompt_formats():
	query = "What is the capital of France?"
	formatted = await ROUTER_SYSTEM_PROMPT.ainvoke({"query": query})
	text = formatted.to_string()
	assert "You are a routing assistant" in text
	assert query in text
	assert "retrieve" in text
	assert "direct" in text


@pytest.mark.anyio
async def test_response_prompt_formats():
	context = "Paris is the capital of France."
	question = "Tell me about the capital of France."
	formatted = await RESPONSE_SYSTEM_PROMPT.ainvoke({"context": context, "question": question})
	text = formatted.to_string()
	assert "You are an assistant for question-answering tasks" in text
	assert context in text
	assert question in text
