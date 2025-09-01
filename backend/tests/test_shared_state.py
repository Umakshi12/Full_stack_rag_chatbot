from langchain_core.documents import Document
from src.shared.state import reduce_docs


def test_add_new_document():
	existing = []
	new_doc = Document(page_content="test content", metadata={"source": "test.pdf", "page": 1})
	result = reduce_docs(existing, [new_doc])
	assert len(result) == 1
	assert result[0].page_content == "test content"
	assert result[0].metadata["source"] == "test.pdf"
	assert result[0].metadata["page"] == 1


def test_merge_multiple_documents():
	existing = [Document(page_content="initial doc", metadata={"source": "initial.pdf", "page": 1})]
	new_docs = [
		Document(page_content="new doc 1", metadata={"source": "new1.pdf", "page": 1}),
		Document(page_content="new doc 2", metadata={"source": "new2.pdf", "page": 1}),
	]
	result = reduce_docs(existing, new_docs)
	assert len(result) == 3
	assert [d.page_content for d in result] == ["initial doc", "new doc 1", "new doc 2"]
	assert [d.metadata["source"] for d in result] == ["initial.pdf", "new1.pdf", "new2.pdf"]


def test_handle_empty_arrays():
	result = reduce_docs([], [])
	assert len(result) == 0


def test_handle_delete_action():
	existing = [Document(page_content="to be deleted", metadata={"source": "delete.pdf", "page": 1})]
	result = reduce_docs(existing, "delete")
	assert len(result) == 0
