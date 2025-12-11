import uuid

class WorkflowEngine:
    def __init__(self):
        self.graphs = {}
        self.runs = {}

    def create_graph(self, nodes, edges):
        graph_id = str(uuid.uuid4())
        self.graphs[graph_id] = {"nodes": nodes, "edges": edges}
        return graph_id

    def run_graph(self, graph_id, state):
        graph = self.graphs[graph_id]
        nodes = graph["nodes"]
        edges = graph["edges"]

        run_id = str(uuid.uuid4())
        log = []
        current = "start"

        while current:
            fn = nodes[current]
            state = fn(state)
            log.append({"node": current, "state": state.copy()})

            next_step = edges.get(current)

            if isinstance(next_step, str) or next_step is None:
                current = next_step
            else:
                for cond, nxt in next_step.items():
                    if eval(cond, {}, {"state": state}):
                        current = nxt
                        break

        self.runs[run_id] = {"final_state": state, "log": log}
        return run_id, state, log

    def get_state(self, run_id):
        return self.runs.get(run_id, {"error": "invalid run id"})
