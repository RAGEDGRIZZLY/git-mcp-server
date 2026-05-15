from pydantic import BaseModel
from typing import Dict, Any

class RequestBody(BaseModel):
    repo_path: str
    params: Dict[str, Any]
