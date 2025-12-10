from fastapi import FastAPI, HTTPException
from .models import GraphConfig, RunRequest
from .engine import create_graph, run_graph, RUNS
from .workflows import create_summarization_workflow

app = FastAPI()

@app.on_event("startup")
def startup_event():
    create_summarization_workflow()

@app.post("/graph/create")
def create_graph_endpoint(config: GraphConfig):
    graph_id = create_graph(config)
    return {"graph_id": graph_id}

@app.post("/graph/run")
def run_graph_endpoint(request: RunRequest):
    try:
        run_state = run_graph(request.graph_id, request.initial_state)
        return {
            "run_id": run_state.run_id,
            "final_state": run_state.state,
            "logs": [log.dict() for log in run_state.logs],
        }
    except KeyError:
        raise HTTPException(status_code=404, detail="Graph not found")

@app.get("/graph/state/{run_id}")
def get_state(run_id: str):
    if run_id not in RUNS:
        raise HTTPException(status_code=404, detail="Run not found")
    return RUNS[run_id].dict()
