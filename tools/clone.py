import subprocess
import os

def clone_repository(repo_url: str, destination: str) -> dict:
    try:
        if not os.path.exists(destination):
            os.makedirs(destination)

        result = subprocess.run(
            ["git", "clone", repo_url, destination],
            capture_output=True,
            text=True,
            check=True
        )
        return {"status": "success", "message": result.stdout.strip()}

    except subprocess.CalledProcessError as e:
        return {"status": "error", "message": e.stderr.strip()}
    except Exception as e:
        return {"status": "error", "message": str(e)}
