from fastapi import FastAPI
from app.routers import health

app = FastAPI(
    title="AI-Powered Learning Content Recommendation & Ranking System"
)

app.include_router(health.router)

@app.get("/")
def root():
    return {"message": "Backend Running Successfully!"}
