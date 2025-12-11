from fastapi import FastAPI
from app.engine import WorkflowEngine
from app.workflows import workflow_nodes, workflow_edges
from app.models import RunRequest

app = FastAPI(title="Workflow Engine - Tredence Assignment")
engine = WorkflowEngine()

@app.post("/graph/create")
def create_graph():
    graph_id = engine.create_graph(workflow_nodes, workflow_edges)
    return {"graph_id": graph_id}

@app.post("/graph/run")
def run_graph(req: RunRequest):
    run_id, final_state, log = engine.run_graph(req.graph_id, req.state)
    return {"run_id": run_id, "final_state": final_state, "log": log}

@app.get("/graph/state/{run_id}")
def get_state(run_id: str):
    return engine.get_state(run_id)
