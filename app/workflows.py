def extract_functions(state):
    code = state.get("code", "")
    state["functions"] = code.count("def ")
    return state

def check_complexity(state):
    state["complexity"] = state["functions"] * 2
    return state

def detect_issues(state):
    state["issues"] = max(0, 5 - state["functions"])
    return state

def suggest_improvements(state):
    score = 10 - state["issues"] - state["complexity"]
    state["quality_score"] = score
    return state

workflow_nodes = {
    "start": extract_functions,
    "complexity": check_complexity,
    "issues": detect_issues,
    "improve": suggest_improvements
}

workflow_edges = {
    "start": "complexity",
    "complexity": "issues",
    "issues": "improve",
    "improve": {
        "state['quality_score'] < 7": "issues",
        "True": None
    }
}
