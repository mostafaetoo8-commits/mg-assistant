from fastapi import FastAPI

app = FastAPI(title="MG Assistant")

@app.get("/")
def home():
    return {
        "status": "running",
        "project": "MG Assistant",
        "message": "MG Assistant is ready"
    }

@app.get("/health")
def health():
    return {"ok": True}
