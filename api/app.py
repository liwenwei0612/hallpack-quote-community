from pathlib import Path
from fastapi import FastAPI
from fastapi.responses import FileResponse
from .model import Spec, calculate

app = FastAPI(title="Tube Quote Community")
web = Path(__file__).resolve().parents[1] / "web"


@app.get("/")
def home():
    return FileResponse(web / "index.html")


@app.post("/api/quote/tube")
def quote(spec: Spec):
    sizes = sorted({spec.quantity, min(100000, spec.quantity * 2), min(100000, spec.quantity * 5)})
    return [{"quantity": n, **calculate(spec.model_copy(update={"quantity": n}))} for n in sizes]
