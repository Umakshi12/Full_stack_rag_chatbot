from __future__ import annotations
from dataclasses import dataclass
from typing import Any, Dict
from ..shared.configuration import BaseConfiguration, ensure_base_configuration

DEFAULT_DOCS_FILE = "./src/sample_docs.json"


@dataclass
class IndexConfiguration(BaseConfiguration):
	docs_file: str = DEFAULT_DOCS_FILE
	use_sample_docs: bool = False


def ensure_index_configuration(config: Dict[str, Any] | None) -> IndexConfiguration:
	cfg = (config or {}).get("configurable", {})
	base = ensure_base_configuration(cfg)
	return IndexConfiguration(
		retriever_provider=base.retriever_provider,
		filter_kwargs=base.filter_kwargs,
		k=base.k,
		docs_file=cfg.get("docsFile", DEFAULT_DOCS_FILE),
		use_sample_docs=cfg.get("useSampleDocs", False),
	)
