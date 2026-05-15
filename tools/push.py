import subprocess
import os

def push_repository(repo_path: str, remote: str = "origin", branch: str = "main") -> dict:
    if not os.path.isdir(repo_path):
        return {
            "status": "error",
            "message": f"Invalid repository path: {repo_path}"
        }

    try:
        result = subprocess.run(
            ["git", "-C", repo_path, "push", remote, branch],
            capture_output=True,
            text=True,
            check=True
        )
        return {
            "status": "success",
            "message": f"Pushed to {remote}/{branch} successfully.",
            "details": result.stdout.strip()
        }

    except subprocess.CalledProcessError as e:
        return {
            "status": "error",
            "message": "Git push failed.",
            "details": e.stderr.strip() if e.stderr else str(e)
        }

    except Exception as e:
        return {
            "status": "error",
            "message": "Unexpected error during push.",
            "details": str(e)
        }
