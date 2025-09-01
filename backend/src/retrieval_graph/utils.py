from langchain_core.documents import Document


def format_doc(doc: Document) -> str:
	metadata = doc.metadata or {}
	meta = " ".join([f"{k}={v}" for k, v in metadata.items()])
	meta_str = f" {meta}" if meta else ""
	return f"<document{meta_str}>\n{doc.page_content}\n</document>"


def format_docs(docs: list[Document] | None) -> str:
	if not docs:
		return "<documents></documents>"
	formatted = "\n".join(format_doc(d) for d in docs)
	return f"<documents>\n{formatted}\n</documents>"
