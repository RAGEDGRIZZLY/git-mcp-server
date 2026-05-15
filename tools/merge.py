# tools/merge.py

from git import Repo

def merge_branches(repo_path, params):
    repo = Repo(repo_path)
    try:
        current_branch = repo.active_branch.name
        target_branch = params["target_branch"]
        repo.git.merge(target_branch)
        return {"success": f"Merged branch '{target_branch}' into '{current_branch}'"}
    except Exception as e:
        return {"error": f"Merge failed: {str(e)}"}

# This is what dispatcher.py looks for
def run(params):
    return merge_branches(params["repo_path"], params)
