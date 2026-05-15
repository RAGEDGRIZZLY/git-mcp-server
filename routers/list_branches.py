# routers/list_branches.py

from fastapi import APIRouter
import subprocess
import os

router = APIRouter()

@router.get("/list_branches")
def list_branches(repo_path: str):
    try:
        result = subprocess.run(
            ["git", "-C", repo_path, "branch"],
            capture_output=True,
            text=True,
            check=True
        )
        return {"branches": result.stdout.strip().split("\n")}
    except subprocess.CalledProcessError as e:
        return {"error": str(e)}
