from fastapi import FastAPI
from backend.routes import router

app = FastAPI(title="Voice AI Agent")

app.include_router(router)

@app.get("/")
def health():
    return {"status": "running"}