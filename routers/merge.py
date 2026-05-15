from fastapi import APIRouter, HTTPException, Request
from pydantic import BaseModel
from tools import merge  # This function must exist

router = APIRouter()

class MergeRequest(BaseModel):
    repo_path: str
    params: dict

@router.post("/merge")
async def merge_route(request: Request):
    data = await request.json()
    return merge.run(data)
