"""FastAPI application entry point."""

from fastapi import FastAPI

from src.brands.router import router as brands_router
from src.careers.router import router as careers_router

app = FastAPI(
    title="Scraping API",
    description="API for scraping SMG brands and career opportunities",
    version="1.0.0",
)

app.include_router(brands_router)
app.include_router(careers_router)


@app.get("/")
def root():
    return {"status": "healthy"}
