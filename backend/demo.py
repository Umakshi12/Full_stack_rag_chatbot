import os
import sys
import asyncio
from dotenv import load_dotenv

# Ensure top-level package 'src' is importable
CURRENT_DIR = os.path.dirname(__file__)
PKG_ROOT = os.path.join(CURRENT_DIR)
SRC_PKG = os.path.join(CURRENT_DIR, "src")
if PKG_ROOT not in sys.path:
	sys.path.insert(0, PKG_ROOT)
if SRC_PKG not in sys.path:
	sys.path.insert(0, SRC_PKG)

from src.retrieval_graph.graph import graph  # noqa: E402


def get_question_from_args() -> str:
	if len(sys.argv) > 1:
		return " ".join(sys.argv[1:])
	return "What is this document about?"


async def run_demo() -> None:
	load_dotenv()
	question = get_question_from_args()
	print("Creating input and starting stream...\n")

	input_payload = {
		"messages": [],
		"query": question,
	}

	# Optional: configure provider/model and retriever k
	config = {
		"configurable": {
			# "queryModel": os.getenv("DEMO_QUERY_MODEL", "openai/gpt-4o-mini"),
			"queryModel": os.getenv("DEMO_QUERY_MODEL","Ollama/gemma3:1b"),
			"retrieverProvider": os.getenv("DEMO_RETRIEVER_PROVIDER", "supabase"),
			"k": int(os.getenv("DEMO_K", "5")),
		},
	}

	# Stream graph events
	async for event in graph.astream_events(input_payload, config=config, version="v2"):
		event_type = event.get("event")
		if event_type == "on_chain_start":
			name = event.get("name", "")
			print(f"→ start: {name}")
		elif event_type == "on_chain_end":
			name = event.get("name", "")
			print(f"← end:   {name}")
		elif event_type == "on_tool_start":
			name = event.get("name", "tool")
			print(f"⋯ tool start: {name}")
		elif event_type == "on_tool_end":
			name = event.get("name", "tool")
			print(f"⋯ tool end:   {name}")
		elif event_type == "on_chat_model_stream" or event_type == "on_chat_model_end":
			# Best-effort printing of model output tokens/final content
			data = event.get("data", {})
			chunk = data.get("chunk") or data.get("output")
			if chunk:
				try:
					text = getattr(chunk, "content", None) or str(chunk)
					if text:
						print(text, end="", flush=True)
				except Exception:
					pass

	print("\n\nStream completed.\n")


if __name__ == "__main__":
	asyncio.run(run_demo())
