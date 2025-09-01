from __future__ import annotations
from dataclasses import dataclass
from typing import Any, Dict
from ..shared.configuration import BaseConfiguration, ensure_base_configuration


@dataclass
class AgentConfiguration(BaseConfiguration):
	# query_model: str = "openai/gpt-4o"
	query_model:str = "Ollama/gemma3:1b"


def ensure_agent_configuration(config: Dict[str, Any] | None) -> AgentConfiguration:
	cfg = (config or {}).get("configurable", {})
	base = ensure_base_configuration(cfg)
	return AgentConfiguration(
		retriever_provider=base.retriever_provider,
		filter_kwargs=base.filter_kwargs,
		k=base.k,
		# query_model=cfg.get("queryModel", "openai/gpt-4o"),
		query_model = cfg.get("queryModel","Ollama/gemma3:1b")
	)
