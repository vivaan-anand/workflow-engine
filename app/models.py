from typing import Dict, Any, Optional, List
from pydantic import BaseModel

class NodeConfig(BaseModel):
    name: str
    function: str
    next: Optional[str] = None
    next_if_true: Optional[str] = None
    next_if_false: Optional[str] = None
    condition_key: Optional[str] = None

class GraphConfig(BaseModel):
    id: str
    start_node: str
    nodes: Dict[str, NodeConfig]

class RunRequest(BaseModel):
    graph_id: str
    initial_state: Dict[str, Any]

class RunLogEntry(BaseModel):
    node: str
    input_state: Dict[str, Any]
    output_state: Dict[str, Any]
    message: str

class RunState(BaseModel):
    run_id: str
    graph_id: str
    current_node: Optional[str]
    state: Dict[str, Any]
    logs: List[RunLogEntry]
    finished: bool
