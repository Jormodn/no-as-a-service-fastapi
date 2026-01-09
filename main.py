from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
import json
import random
import pathlib

app = FastAPI(title="Reasons API")

DATA_FILE = pathlib.Path(__file__).parent / "reasons.json"

def load_reasons():
    try:
        with DATA_FILE.open("r", encoding="utf-8") as f:
            data = json.load(f)
            if isinstance(data, list) and data:
                return data
    except Exception:
        pass
    return ["No reasons available"]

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
