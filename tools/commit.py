from git import Repo, GitCommandError
import os

def commit_changes(repo_path: str, message: str) -> dict:
    try:
        if not os.path.exists(repo_path):
            return {"status": "error", "message": f"Repository path does not exist: {repo_path}"}

        repo = Repo(repo_path)

        # Check if repo is dirty before committing
        if not repo.is_dirty(untracked_files=True):
            return {"status": "info", "message": "No changes to commit."}

        repo.git.add(A=True)
        repo.index.commit(message)
        return {"status": "success", "message": f"Committed changes with message: '{message}'"}

    except GitCommandError as e:
        return {"status": "error", "message": str(e)}
    except Exception as e:
        return {"status": "error", "message": f"Unexpected error: {str(e)}"}
