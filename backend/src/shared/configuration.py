from __future__ import annotations
from dataclasses import dataclass, field
from typing import Any, Dict


@dataclass
class BaseConfiguration:
	retriever_provider: str = "supabase"
	filter_kwargs: Dict[str, Any] = field(default_factory=dict)
	k: int = 5


def ensure_base_configuration(configurable: Dict[str, Any] | None) -> BaseConfiguration:
	cfg = configurable or {}
	return BaseConfiguration(
		retriever_provider=cfg.get("retrieverProvider", "supabase"),
		filter_kwargs=cfg.get("filterKwargs", {}),
		k=cfg.get("k", 5),
	)
