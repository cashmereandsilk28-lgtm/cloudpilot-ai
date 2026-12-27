from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel

from app.plugins import PLUGINS

ROOT = Path(__file__).resolve().parent

app = FastAPI(
    title="CloudPilot AI",
    description="A starter platform for modular workflow automation.",
    version="0.1.0",
)

app.mount("/static", StaticFiles(directory=ROOT / "static"), name="static")


class PluginPayload(BaseModel):
    text: str | None = None
    task: str | None = None


@app.get("/", include_in_schema=False)
def dashboard():
    return FileResponse(ROOT / "static" / "index.html")


@app.get("/health")
def health():
    return {"status": "ok", "project": "CloudPilot AI"}


@app.get("/api/plugins")
def list_plugins():
    return {
        "plugins": [
            {"name": name, "description": plugin["description"]}
            for name, plugin in PLUGINS.items()
        ]
    }


@app.post("/api/plugins/{plugin_name}/run")
def run_plugin(plugin_name: str, payload: PluginPayload):
    plugin = PLUGINS.get(plugin_name)
    if plugin is None:
        raise HTTPException(status_code=404, detail="Plugin not found")

    try:
        return {"plugin": plugin_name, "result": plugin["run"](payload.model_dump(exclude_none=True))}
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
