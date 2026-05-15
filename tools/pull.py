import subprocess

def pull_branch(repo_path, remote="origin", branch="main"):
    try:
        result = subprocess.run(
            ["git", "-C", repo_path, "pull", remote, branch, "--allow-unrelated-histories"],
            capture_output=True,
            text=True,
            check=True
        )
        return {"status": "success", "message": result.stdout}
    except subprocess.CalledProcessError as e:
        return {
            "status": "error",
            "message": "Git pull failed.",
            "details": e.stderr
        }
