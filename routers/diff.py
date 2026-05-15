from fastapi import APIRouter, Request
from tools.diff import get_diff

router = APIRouter()

@router.post("/diff")
async def diff_route(request: Request):
    data = await request.json()
    repo_path = data.get("repo_path")
    
    if not repo_path:
        return {"status": "error", "message": "Missing 'repo_path' in request body"}
    
    return get_diff(repo_path)
