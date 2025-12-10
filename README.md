# Mini Workflow Engine — Option B (Summarization Workflow)

This project implements a minimal workflow engine as described in the interview assignment.  
The engine supports:

- Node-based workflow execution  
- Shared mutable state  
- A registry-based tool system  
- Sequential execution  
- Looping logic  
- Full logs at each step  
- FastAPI API with 3 required endpoints  

The included workflow is **Option B — Summarization Pipeline**, which takes a long text, chunks it, produces intermediate summaries, merges them, and refines them until the final summary meets a length limit.

---

##  Features

###  Workflow Engine
- Graph execution with nodes
- Each node executes a registered tool
- Shared `state` object passed across nodes
- Looping condition inside the `refine` step

###  Tool Registry
Tools implemented:
- `split_text`
- `generate_summaries`
- `merge_summaries`
- `refine_summary`

###  FastAPI Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/graph/create` | Register a new workflow |
| POST | `/graph/run` | Execute a workflow |
| GET | `/graph/state/{run_id}` | Retrieve run state + logs |

---

##  Project Structure

workflow-engine/
│
├── app/
│ ├── engine.py
│ ├── models.py
│ ├── tools.py
│ ├── workflows.py
│ └── main.py
│
├── requirements.txt
└── README.md

yaml
Copy code

---

##  Installation

```bash
pip install -r requirements.txt
 Running the API Server
bash
Copy code
uvicorn app.main:app --reload
Open Swagger docs at:

bash
Copy code
http://localhost:8000/docs
Example Request
POST → /graph/run

json
Copy code
{
  "graph_id": "summarization_workflow",
  "initial_state": {
    "text": "your long text goes here...",
    "max_chunk_len": 50,
    "summary_limit": 100
  }
}
Output Example
Chunks

Summaries

Merged summary

Refined final summary

Detailed logs for all nodes

 Notes
No machine learning or external APIs are used—completely deterministic.

You can extend the workflow engine by adding new tools and graph configurations.

 Future Improvements (If More Time Was Given)
Async node execution

Parallel nodes

Persistent database storage

WebSocket log streaming

A DSL for defining workflows