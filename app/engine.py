import uuid
from typing import Dict, Any
from .models import GraphConfig, RunState, RunLogEntry
from .tools import get_tool

GRAPHS: Dict[str, GraphConfig] = {}
RUNS: Dict[str, RunState] = {}

def create_graph(config: GraphConfig) -> str:
    GRAPHS[config.id] = config
    return config.id

def _execute_node(node_config, state: Dict[str, Any]):
    tool = get_tool(node_config.function)
    input_state = state.copy()
    state = tool(state)
    log = RunLogEntry(
        node=node_config.name,
        input_state=input_state,
        output_state=state.copy(),
        message=f"Executed {node_config.function}"
    )
    return state, node_config.next, log

def run_graph(graph_id: str, initial_state: Dict[str, Any]) -> RunState:
    graph = GRAPHS[graph_id]
    run_id = str(uuid.uuid4())
    state = initial_state.copy()
    current = graph.start_node
    logs = []

    while current is not None:
        node_cfg = graph.nodes[current]
        state, next_node, log = _execute_node(node_cfg, state)
        logs.append(log)

        if node_cfg.name == "refine" and state.get("summary_length", 0) > state.get("summary_limit", 300):
            next_node = "refine"

        current = next_node

    run_state = RunState(
        run_id=run_id,
        graph_id=graph_id,
        current_node=None,
        state=state,
        logs=logs,
        finished=True
    )
    RUNS[run_id] = run_state
    return run_state
