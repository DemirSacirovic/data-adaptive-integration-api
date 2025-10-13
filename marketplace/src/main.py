"""FastAPI application entry point."""

from fastapi import FastAPI


app = FastAPI(
    title="Scraping API",
    description="API for scraping SMG brands and career opportunities",
    version="1.0.0",
)


@app.get("/")
def root():
    return {"status": "healthy"}
