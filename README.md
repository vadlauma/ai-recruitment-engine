# AI Recruitment Engine

Backend quick start (Windows):

1. Activate the project's virtual environment:

```powershell
.\.venv\Scripts\Activate.ps1
```

2. Install dependencies:

```powershell
.\.venv\Scripts\python.exe -m pip install -r backend/requirements.txt
```

3. Run the backend:

```powershell
.\.venv\Scripts\python.exe backend\app.py
```

Endpoints:

- `GET /` - root
- `GET /health` - health check
- `POST /match` - match resume JSON: {"resume_text": "..."}
  - returns `text_score` (vector similarity), `skill_score` (percent of job skills found), and `final_score` (currently equal to `skill_score`)

Frontend usage:

- Open `frontend/index.html` in a browser **via HTTP** (e.g. run `python -m http.server` from the `frontend` folder) to avoid cross‑origin issues.
- The backend now enables CORS so the page can send `fetch` requests to `http://127.0.0.1:5000/match`.

Notes:
- For production use, run behind a WSGI server. See `Procfile` for a simple example.
