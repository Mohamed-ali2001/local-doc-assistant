# api/main.py

from fastapi import FastAPI
from api.routes import ingest, ask

app = FastAPI(title="Local Document AI Assistant")

# include our route files
app.include_router(ingest.router, prefix="/v1", tags=["ingest"])
app.include_router(ask.router, prefix="/v1", tags=["ask"])

@app.get("/")
def read_root():
    return {"message": "Local Document AI Assistant is running"}
