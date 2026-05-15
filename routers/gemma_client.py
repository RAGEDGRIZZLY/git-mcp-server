import requests
import re
import os

OLLAMA_URL = "http://localhost:11434/api/generate"

def query_gemma(prompt):
    payload = {
        "model": "gemma",
        "prompt": f"Convert this natural language Git request to a valid one-line Git command: {prompt}",
        "stream": False
    }

    response = requests.post(OLLAMA_URL, json=payload)
    response.raise_for_status()
    result = response.json()
    full_response = result.get("response", "")

    # Extract the git command (in or outside code blocks)
    match = re.search(r"```(?:bash)?\s*(git[^\n\r`]*)", full_response)
    git_command = match.group(1).strip() if match else full_response.strip()

    tool = "git"  # fallback
    params = {}

    if "git clone" in git_command:
        tool = "clone"
        parts = git_command.split()
        if len(parts) >= 3:
            params["url"] = parts[2]
            params["destination"] = parts[3] if len(parts) > 3 else os.getcwd()

    elif "git pull" in git_command:
        tool = "pull"
        parts = git_command.split()
        if "origin" in parts:
            idx = parts.index("origin")
            branch = parts[idx + 1] if len(parts) > idx + 1 else "main"
            params["repo_path"] = os.getcwd()
            params["branch"] = branch
        else:
            params["repo_path"] = os.getcwd()
            params["branch"] = "main"

    elif "git push" in git_command:
        tool = "push"
        params["repo_path"] = os.getcwd()

    elif "git commit" in git_command:
        tool = "commit"
        msg_match = re.search(r'-m\s+"(.+?)"', git_command)
        if msg_match:
            params["message"] = msg_match.group(1)
        params["repo_path"] = os.getcwd()

    elif "git diff" in git_command:
        tool = "diff"
        params["repo_path"] = os.getcwd()

    elif "git log" in git_command:
        tool = "log"
        params["repo_path"] = os.getcwd()

    elif "git branch" in git_command:
        tool = "branch"
        parts = git_command.strip().split()
        if len(parts) >= 3:
            params["repo_path"] = os.getcwd()
            params["branch_name"] = parts[-1]

    return {
        "tool": tool,
        "params": params,
        "raw_command": git_command
    }
