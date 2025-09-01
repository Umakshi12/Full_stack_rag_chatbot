from __future__ import annotations
from typing import List, Dict, Any
from langchain_core.documents import Document
from ..shared.state import reduce_docs as _reduce_docs


class IndexState:
	docs: List[Document]

	def __init__(self):
		self.docs = []

	def reduce_docs(self, new_docs: List[Document] | List[Dict[str, Any]] | List[str] | str):
		self.docs = _reduce_docs(self.docs, new_docs)
