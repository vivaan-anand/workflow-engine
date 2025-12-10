from .models import GraphConfig, NodeConfig
from .engine import create_graph

def create_summarization_workflow() -> str:
    graph = GraphConfig(
        id="summarization_workflow",
        start_node="split",
        nodes={
            "split": NodeConfig(name="split", function="split_text", next="summarize"),
            "summarize": NodeConfig(name="summarize", function="generate_summaries", next="merge"),
            "merge": NodeConfig(name="merge", function="merge_summaries", next="refine"),
            "refine": NodeConfig(name="refine", function="refine_summary", next=None),
        }
    )
    return create_graph(graph)
