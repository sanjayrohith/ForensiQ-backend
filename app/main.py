from fastapi import FastAPI
from app.api.analyze import router as analyze_router

app = FastAPI(
    title="ForensiQ API",
    description="Explainable AI backend for document forensics",
    version="0.1.0"
)

app.include_router(analyze_router, prefix="/api")

@app.get("/")
def health():
    return {"status": "ForensiQ backend running"}
