from fastapi import FastAPI

app = FastAPI(title="Inventario Local")

@app.get("/health")
def read_health():
    return {"status": "ok"}