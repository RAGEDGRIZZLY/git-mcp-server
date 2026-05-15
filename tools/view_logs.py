import subprocess
import os

def view_logs(repo_path: str, max_count: int = 10) -> dict:
    if not os.path.isdir(repo_path):
        return {
            "status": "error",
            "message": f"Invalid repository path: {repo_path}"
        }

    try:
        result = subprocess.run(
            ["git", "-C", repo_path, "log", f"--max-count={max_count}", "--oneline"],
            capture_output=True,
            text=True,
            check=True
        )
        return {
            "status": "success",
            "logs": result.stdout.strip()
        }

    except subprocess.CalledProcessError as e:
        return {
            "status": "error",
            "message": "Failed to view logs.",
            "details": e.stderr.strip() if e.stderr else str(e)
        }

    except Exception as e:
        return {
            "status": "error",
            "message": "Unexpected error occurred while viewing logs.",
            "details": str(e)
        }
