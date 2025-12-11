from pydantic import BaseModel
from typing import Dict, Any

class RunRequest(BaseModel):
    graph_id: str
    state: Dict[str, Any]
