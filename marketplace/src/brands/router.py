from fastapi import APIRouter

from .service import scrape_brands
from .schemas import BrandsResponse

router = APIRouter(prefix="/brands", tags=["brands"])


@router.get("/", response_model=BrandsResponse)
def get_brands():
    brands = scrape_brands()
    return brands
