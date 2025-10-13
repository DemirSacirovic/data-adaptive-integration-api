from fastapi import APIRouter

from .service import scrape_brands

router = APIRouter(prefix="/brands", tags=["brands"])


@router.get("/")
def get_brands():
    brands = scrape_brands()
    return brands
