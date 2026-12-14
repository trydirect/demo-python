# demo-python

A minimal FastAPI app for TryDirect previews.

It has no `Dockerfile` and no `stacker.yml` on purpose: a preview of this
repository is built from the code alone, so it exercises the Python
detection (requirements.txt, FastAPI, `uvicorn app.main:app` on `$PORT`).

Run locally:

```bash
pip install -r requirements.txt
uvicorn app.main:app --port 8000
```

- `/` - a page that names the Python version
- `/health` - `{"status": "ok"}`
