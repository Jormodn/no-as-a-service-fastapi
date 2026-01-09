from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
import json
import random
import pathlib
import os

app = FastAPI(title="Reasons API")

def find_reasons_file():
    """Find reasons.json in multiple locations."""
    candidates = [
        pathlib.Path(__file__).parent / "reasons.json",
        pathlib.Path.cwd() / "reasons.json",
        pathlib.Path("/app/reasons.json"),
    ]
    for path in candidates:
        if path.exists():
            return path
    return pathlib.Path(__file__).parent / "reasons.json"

DATA_FILE = find_reasons_file()

def load_reasons():
    try:
        with DATA_FILE.open("r", encoding="utf-8") as f:
            data = json.load(f)
            if isinstance(data, list) and data:
                return data
    except Exception as e:
        print(f"Fehler beim Laden von {DATA_FILE}: {e}")
    return ["Gründe nicht verfügbar"]

reasons = load_reasons()


@app.get("/{full_path:path}")
async def any_path(full_path: str, request: Request):
    addr = "/" + full_path
    return JSONResponse({"address": addr, "reason": random.choice(reasons)})


@app.get("/")
async def root():
    return JSONResponse({"address": "/", "reason": random.choice(reasons)})


if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
