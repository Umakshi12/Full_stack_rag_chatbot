from __future__ import annotations
from typing import Tuple
# from langchain_openai import ChatOpenAI
from langchain_community.llms import Ollama
# llm = Ollama(model = "gemma3:1b")


def parse_provider_and_model(value: str) -> Tuple[str, str]:
	if "/" in value:
		provider, model = value.split("/", 1)
		return provider, model
	# return "openai", value
	return "ollama",value


def load_chat_model(provider_and_model: str):
	provider, model = parse_provider_and_model(provider_and_model)
	# if provider == "openai":
	# 	return ChatOpenAI(model=model)
	if provider == 'ollama' or provider == 'Ollama':
		return Ollama(model = "gemma3:1b")
	raise RuntimeError(f"Unsupported provider: {provider}")
