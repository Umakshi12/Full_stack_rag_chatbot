from __future__ import annotations
from typing import Any, Dict, List, Sequence
from uuid import uuid4
from langchain_core.documents import Document


def reduce_docs(
	existing: Sequence[Document] | None,
	new_docs: Sequence[Document] | Sequence[Dict[str, Any]] | Sequence[str] | str | None,
) -> List[Document]:
	if new_docs == "delete":
		return []

	existing_list: List[Document] = list(existing) if existing else []
	existing_ids = {doc.metadata.get("uuid") for doc in existing_list if isinstance(doc.metadata, dict)}

	if isinstance(new_docs, str):
		doc_id = str(uuid4())
		return existing_list + [Document(page_content=new_docs, metadata={"uuid": doc_id})]

	new_list: List[Document] = []
	if isinstance(new_docs, (list, tuple)):
		for item in new_docs:
			if isinstance(item, str):
				item_id = str(uuid4())
				new_list.append(Document(page_content=item, metadata={"uuid": item_id}))
				existing_ids.add(item_id)
			elif isinstance(item, Document):
				metadata = item.metadata or {}
				item_id = metadata.get("uuid") or str(uuid4())
				if item_id not in existing_ids:
					new_list.append(Document(page_content=item.page_content, metadata={**metadata, "uuid": item_id}))
					existing_ids.add(item_id)
			elif isinstance(item, dict):
				metadata = item
				item_id = metadata.get("uuid") or str(uuid4())
				if item_id not in existing_ids:
					new_list.append(Document(page_content="", metadata={**metadata, "uuid": item_id}))
					existing_ids.add(item_id)

	return existing_list + new_list
