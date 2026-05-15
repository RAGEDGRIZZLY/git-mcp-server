# routers/commander_dispatcher.py

import importlib

TOOL_MAP = {
    "diff": "tools.diff",
    "clone": "tools.clone",
    "commit": "tools.commit",
    "push": "tools.push",
    "pull": "tools.pull",
    "branch": "tools.branch",
    "log": "tools.viewlogs",
    "merge": "tools.merge",  # ✅ Merge tool added here
    # Add other tools as needed
}

def dispatch_command(tool_name: str, params: dict):
    try:
        if tool_name not in TOOL_MAP:
            return {"error": f"Tool '{tool_name}' is not supported."}

        module_path = TOOL_MAP[tool_name]
        tool_module = importlib.import_module(module_path)

        if hasattr(tool_module, "run"):
            return tool_module.run(params)
        else:
            return {"error": f"Tool '{tool_name}' does not have a 'run' function."}
    except Exception as e:
        return {"error": f"Failed to perform Git operation: {str(e)}"}
