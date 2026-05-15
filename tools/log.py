import subprocess

def get_log(repo_path, max_count=10):
    try:
        result = subprocess.run(
            ['git', '-C', repo_path, 'log', f'--pretty=format:%h - %s', f'--max-count={max_count}'],
            capture_output=True,
            text=True
        )
        if result.returncode != 0:
            return {"status": "error", "message": result.stderr.strip()}

        logs = []
        for line in result.stdout.strip().split('\n'):
            if ' - ' in line:
                commit_hash, message = line.split(' - ', 1)
                logs.append({
                    "commit": commit_hash,
                    "message": message
                })
        return {"status": "success", "commits": logs}
    except Exception as e:
        return {"status": "error", "message": str(e)}
