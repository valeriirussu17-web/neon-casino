
from fastapi import FastAPI
from datetime import datetime, timezone

app = FastAPI(
    title="NEON//CASINO API",
    version="1.0.0"
)

@app.get("/")
def home():
    return {
        "project": "NEON//CASINO",
        "status": "online",
        "mode": "development",
        "time": datetime.now(timezone.utc).isoformat()
    }

@app.get("/health")
def health():
    return {"status": "healthy"}
