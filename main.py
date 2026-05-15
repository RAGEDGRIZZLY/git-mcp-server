from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Optional
from tools.clone import clone_repository
from tools.branch import create_branch
from tools.commit import commit_changes
from tools.diff import run as get_diff

from tools.list_branches import list_branches
from tools.log import get_log
from tools.merge import merge_branches
from tools.pull import pull_branch
from tools.push import push_repository
from tools.view_logs import view_logs
from routers.nl_command import router as nl_command_router
from routers.list_branches import router as list_branches_router
from routers import  merge
import cli



app = FastAPI()
app.include_router(nl_command_router)
app.include_router(list_branches_router)
app.include_router(merge.router)
app.include_router(cli.router)




class RepoAction(BaseModel):
    repo_path: Optional[str] = None
    message: Optional[str] = None
    branch_name: Optional[str] = None
    source_branch: Optional[str] = None
    target_branch: Optional[str] = None
    remote: Optional[str] = "origin"
    url: Optional[str] = None
    destination: Optional[str] = None
    max_count: Optional[int] = 10

@app.post("/clone")
def clone(action: RepoAction):
    if not action.url or not action.destination:
        raise HTTPException(status_code=400, detail="Missing URL or destination path")
    return clone_repository(action.url, action.destination)

@app.post("/create-branch")
def branch(action: RepoAction):
    if not action.repo_path or not action.branch_name:
        raise HTTPException(status_code=400, detail="Missing repo path or branch name")
    return create_branch(action.repo_path, action.branch_name)

@app.post("/commit")
def commit(action: RepoAction):
    if not action.repo_path or not action.message:
        raise HTTPException(status_code=400, detail="Missing repo path or commit message")
    return commit_changes(action.repo_path, action.message)

@app.post("/diff")
def diff(repo_path: str):
    if not repo_path:
        raise HTTPException(status_code=400, detail="Missing repo path")
    return get_diff(repo_path)

@app.get("/branches")
def branches(repo_path: str):
    if not repo_path:
        raise HTTPException(status_code=400, detail="Missing repo path")
    return list_branches(repo_path)

@app.get("/log")
def log(repo_path: str, max_count: int = 10):
    if not repo_path:
        raise HTTPException(status_code=400, detail="Missing repo path")
    return get_log(repo_path, max_count)

@app.post("/merge")
def merge(action: RepoAction):
    if not action.repo_path or not action.source_branch or not action.target_branch:
        raise HTTPException(status_code=400, detail="Missing repo path, source branch, or target branch")
    return merge_branches(action.repo_path, action.source_branch, action.target_branch)

@app.post("/pull")
def pull(action: RepoAction):
    if not action.repo_path:
        raise HTTPException(status_code=400, detail="Missing repo path")
    return pull_branch(action.repo_path, action.remote)

@app.post("/push")
def push(action: RepoAction):
    if not action.repo_path:
        raise HTTPException(status_code=400, detail="Missing repo path")
    branch = action.branch_name or "main"
    return push_repository(action.repo_path, action.remote, branch)

@app.get("/view-logs")
def logs(repo_path: str, max_count: int = 10):
    if not repo_path:
        raise HTTPException(status_code=400, detail="Missing repo path")
    return view_logs(repo_path, max_count)

@app.get("/")
def root():
    return {"status": "MCP Git Server is running"}

@app.get("/status")
def status():
    return {"status": "running"}
