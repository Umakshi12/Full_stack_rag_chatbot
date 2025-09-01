from __future__ import annotations
from typing import Any, Dict, Literal
from langgraph.graph import StateGraph, START, END
from langchain_core.messages import HumanMessage
from pydantic import BaseModel, Field
from .state import AgentState
from .prompts import ROUTER_SYSTEM_PROMPT, RESPONSE_SYSTEM_PROMPT
from .configuration import ensure_agent_configuration
from ..shared.utils import load_chat_model
from ..shared.retrieval import make_retriever
from .utils import format_docs
from backend.src.shared import retrieval


class RouteSchema(BaseModel):
	route: Literal["retrieve", "direct"] = Field(...)
	directAnswer: str | None = None


async def check_query_type(state: AgentState, config: Dict[str, Any]) -> Dict[str, Any]:
	configuration = ensure_agent_configuration(config)
	model = load_chat_model(configuration.query_model)
	prompt = await ROUTER_SYSTEM_PROMPT.ainvoke({"query": state.query})
	structured = await model.with_structured_output(RouteSchema).ainvoke(prompt.to_string())
	return {"route": structured.route}


async def answer_query_directly(state: AgentState, config: Dict[str, Any]) -> Dict[str, Any]:
	configuration = ensure_agent_configuration(config)
	model = load_chat_model(configuration.query_model)
	user_msg = HumanMessage(state.query)
	response = await model.ainvoke([user_msg])
	return {"messages": [user_msg, response]}


async def retrieve_documents(state: AgentState, config: Dict[str, Any]) -> Dict[str, Any]:
	retriever = await make_retriever(config)
	response = await retriever.ainvoke(state.query)
	return {"documents": response}


async def generate_response(state: AgentState, config: Dict[str, Any]) -> Dict[str, Any]:
	configuration = ensure_agent_configuration(config)
	context = format_docs(state.documents)
	model = load_chat_model(configuration.query_model)
	formatted = await RESPONSE_SYSTEM_PROMPT.ainvoke({"question": state.query, "context": context})
	user_msg = HumanMessage(state.query)
	formatted_msg = HumanMessage(formatted.to_string())
	message_history = [*getattr(state, "messages", []), formatted_msg]
	response = await model.ainvoke(message_history)
	return {"messages": [user_msg, response]}


async def route_query(state: AgentState) -> str:
	if not state.route:
		raise RuntimeError("Route is not set")
	return "retrieveDocuments" if state.route == "retrieve" else "directAnswer"


builder = StateGraph(AgentState)

builder.add_node("checkQueryType", check_query_type)

builder.add_node("retrieveDocuments", retrieve_documents)

builder.add_node("generateResponse", generate_response)

builder.add_node("directAnswer", answer_query_directly)

builder.add_edge(START, "checkQueryType")

builder.add_conditional_edges("checkQueryType", route_query, ["retrieveDocuments", "directAnswer"])

builder.add_edge("retrieveDocuments", "generateResponse")

builder.add_edge("generateResponse", END)

builder.add_edge("directAnswer", END)

retrieval_graph = builder.compile()
