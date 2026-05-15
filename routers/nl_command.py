from fastapi import APIRouter, Request
from tools import merge
import requests
import json
import os

router = APIRouter()

@router.post("/merge")
async def merge_route(request: Request):
    body = await request.json()
    return merge.run(body)

@router.post("/nl-command")
async def run_nl_command(request: Request):
    prompt_bytes = await request.body()
    prompt = prompt_bytes.decode("utf-8").strip()

    llm_response = requests.post(
        "http://localhost:11434/api/generate",
        json={
            "model": "gemma:2b",
            "prompt": f"""
You are a helpful assistant that converts natural language Git commands into JSON commands.

Assume the Git repository is at "C:/Users/heros/my-project".

Convert this request into JSON with the following format:
{{"tool": "<tool_name>", "params": {{...}}}}

Tool must be one of: clone, branch, commit, diff, list_branches, log, merge, pull, push.

**For the merge tool, always use "branch_name" and "target" as parameter keys.**

Request: {prompt}
""",
            "stream": False
        }
    )

    result_text = llm_response.json().get("response", "").strip()
    print("LLM raw response:", result_text)

    if not result_text.startswith("{") or '"tool"' not in result_text:
        return {
            "error": "Invalid response from LLM. Expected JSON.",
            "llm_response": result_text
        }

    try:
        parsed = json.loads(result_text)
        tool = parsed["tool"]
        params = parsed["params"]
    except Exception as e:
        return {
            "error": "Failed to parse LLM response.",
            "llm_response": result_text,
            "exception": str(e)
        }

    print(f"Dispatching tool: {tool}")
    print(f"With params: {params}")

    if "repo_path" in params and not os.path.exists(params["repo_path"]):
        return {"error": f"repo_path does not exist: {params['repo_path']}"}

    try:
        tool_url = f"http://localhost:8000/{tool}"
        method = "post" if tool in [
            "clone", "commit", "push", "pull", "merge", "branch", "create-branch"
        ] else "get"

        if method == "post":
            tool_response = requests.post(tool_url, json=params)
        else:
            tool_response = requests.get(tool_url, params=params)

        return {
            "result": tool_response.json()
        }

    except Exception as e:
        return {
            "error": "Failed to call tool endpoint.",
            "tool": tool,
            "params": params,
            "exception": str(e)
        }
