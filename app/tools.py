from typing import Callable, Dict, Any

TOOLS: Dict[str, Callable[[Dict[str, Any]], Dict[str, Any]]] = {}

def register_tool(name: str, func: Callable[[Dict[str, Any]], Dict[str, Any]]):
    TOOLS[name] = func

def get_tool(name: str) -> Callable:
    if name not in TOOLS:
        raise ValueError(f"Tool {name} not found")
    return TOOLS[name]

def split_text(state: Dict[str, Any]) -> Dict[str, Any]:
    text = state.get("text", "")
    max_len = state.get("max_chunk_len", 200)
    chunks = [text[i:i + max_len] for i in range(0, len(text), max_len)]
    state["chunks"] = chunks
    return state

def generate_summaries(state: Dict[str, Any]) -> Dict[str, Any]:
    chunks = state.get("chunks", [])
    summaries = [ch[:100] for ch in chunks]
    state["summaries"] = summaries
    return state

def merge_summaries(state: Dict[str, Any]) -> Dict[str, Any]:
    summaries = state.get("summaries", [])
    merged = " ".join(summaries)
    state["merged_summary"] = merged
    return state

def refine_summary(state: Dict[str, Any]) -> Dict[str, Any]:
    summary = state.get("merged_summary", "")
    limit = state.get("summary_limit", 300)
    refined = summary[:limit]
    state["final_summary"] = refined
    state["summary_length"] = len(refined)
    return state

register_tool("split_text", split_text)
register_tool("generate_summaries", generate_summaries)
register_tool("merge_summaries", merge_summaries)
register_tool("refine_summary", refine_summary)
