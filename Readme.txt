# AI-Powered Git MCP Server

An AI-powered Git automation server built using FastAPI, Ollama, and local LLMs (Gemma/Mistral) that allows users to execute Git operations using natural language commands.

---

# Features

- Natural language Git commands
- Local LLM integration using Ollama
- FastAPI backend server
- Dynamic Git tool dispatching
- Modular architecture
- CLI support
- Git operations automation
- Security validation checks

---

# Tech Stack

- Python
- FastAPI
- Uvicorn
- Ollama
- Gemma / Mistral
- GitPython
- Requests

---

# Project Structure

```text
project/
│
├── main.py
├── cli.py
├── requirements.txt
│
├── routers/
│   ├── nl_command.py
│   ├── mistral_client.py
│   ├── command_dispatch.py
│
├── tools/
│   ├── clone.py
│   ├── commit.py
│   ├── push.py
│   ├── pull.py
│   ├── branch.py
│   ├── merge.py
│   ├── diff.py
│   ├── log.py
│   └── view_logs.py
│
└── venv/
```

---

# Installation Guide

## 1. Clone the Repository

```bash
git clone <your_repository_url>
cd <your_project_folder>
```

---

## 2. Create Virtual Environment

### Windows

```bash
python -m venv venv
venv\Scripts\activate
```

### Linux / Mac

```bash
python3 -m venv venv
source venv/bin/activate
```

---

## 3. Install Dependencies

Create a file named `requirements.txt` and add:

```text
fastapi
uvicorn[standard]
requests
pydantic
gitpython
python-multipart
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

# Ollama Setup

## Install Ollama

Download Ollama from:

```text
https://ollama.com
```

---

## Pull a Model

### Gemma

```bash
ollama pull gemma:2b
```

### Mistral

```bash
ollama pull mistral
```

---

## Start Ollama

```bash
ollama serve
```

Default Ollama URL:

```text
http://localhost:11434
```

---

# Running the FastAPI Server

Start the server using Uvicorn:

```bash
uvicorn main:app --reload
```

Server will run at:

```text
http://localhost:8000
```

---

# Available API Endpoints

| Endpoint | Method | Description |
|---|---|---|
| `/clone` | POST | Clone repository |
| `/commit` | POST | Commit changes |
| `/push` | POST | Push changes |
| `/pull` | POST | Pull changes |
| `/merge` | POST | Merge branches |
| `/branches` | GET | List branches |
| `/log` | GET | View logs |
| `/diff` | GET | View differences |
| `/view-logs` | GET | View formatted logs |
| `/nl-command` | POST | Execute natural language Git commands |
| `/status` | GET | Server status |

---

# Example Natural Language Commands

```text
Create a branch called feature-auth
```

```text
Commit all changes with message "initial commit"
```

```text
Push my changes to GitHub
```

```text
Merge dev into main
```

---

# Workflow

```text
User Input
    ↓
FastAPI Endpoint
    ↓
Gemma/Mistral via Ollama
    ↓
JSON Tool + Parameters
    ↓
Command Dispatcher
    ↓
Git Tool Module
    ↓
Git Operation Execution
    ↓
Response Returned
```

---

# Example LLM Output

```json
{
  "tool": "commit",
  "params": {
    "repo_path": "C:/Users/user/my-project",
    "message": "Initial commit"
  }
}
```

---

# Running CLI Mode

```bash
python cli.py
```

Example:

```text
Enter Git command:
> create a branch called dev
```

---

# Current Features Completed

- FastAPI backend
- Uvicorn integration
- Ollama integration
- Natural language command processing
- Dynamic command dispatching
- Multiple Git operation tools
- CLI support
- Internal API orchestration
- Security validation layer

---

# Future Improvements

- Better error handling
- More Git operations
- Frontend dashboard
- Enhanced security
- Testing suite
- Improved prompt engineering

---

# Author

AI-Powered Git MCP Server Project

Built using FastAPI, local LLM orchestration, and modular Git automation.
