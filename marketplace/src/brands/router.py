from fastapi import APIRouter, HTTPException

from .schemas import BrandsResponse
from .service import scrape_brands

router = APIRouter(prefix="/brands", tags=["brands"])


@router.get("/", response_model=BrandsResponse)
def get_brands(
    include: list[str] | None = None,
    exclude: list[str] | None = None,
):
    """Get SMG brand links grouped by vertical."""
    if include and exclude:
        raise HTTPException(
            status_code=400, detail="Cannot use both 'include' and 'exclude'"
        )

    return scrape_brands(include=include, exclude=exclude)
