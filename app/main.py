"""Demo app for TryDirect previews: a FastAPI service with no Dockerfile and
no stacker.yml, so the preview builds it from the code alone."""

import os
import platform

from fastapi import FastAPI
from fastapi.responses import HTMLResponse

app = FastAPI(title="demo-python")

BUILD = "build 1"


@app.get("/", response_class=HTMLResponse)
def index() -> str:
    return (
        "<!doctype html><title>demo-python</title>"
        f"<h1>hello from stacker, python {platform.python_version()}, {BUILD}</h1>"
    )


@app.get("/health")
def health() -> dict:
    return {"status": "ok", "port": os.environ.get("PORT")}
