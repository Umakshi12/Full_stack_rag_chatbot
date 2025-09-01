from __future__ import annotations
from typing import List, Dict, Any
from langgraph.graph.message import MessagesState
from langchain_core.documents import Document
from ..shared.state import reduce_docs as _reduce_docs


class AgentState(MessagesState):
	query: str
	route: str | None = None
	documents: List[Document] = []

	def reduce_documents(self, new_docs: List[Document] | List[Dict[str, Any]] | List[str] | str):
		self.documents = _reduce_docs(self.documents, new_docs)
