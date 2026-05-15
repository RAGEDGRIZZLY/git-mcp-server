from git import Repo
import os

def list_branches(repo_path: str) -> dict:
    if not os.path.exists(repo_path):
        return {"error": f"Repository path does not exist: {repo_path}"}
    
    try:
        repo = Repo(repo_path)
        branches = [head.name for head in repo.heads]
        return {"branches": branches}
    except Exception as e:
        return {"error": str(e)}
