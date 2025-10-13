from fastapi import APIRouter, HTTPException, Query

from .schemas import BrandsResponse
from .service import scrape_brands

router = APIRouter(prefix="/brands", tags=["brands"])


@router.get("/", response_model=BrandsResponse)
def get_brands(
    include: list[str] | None = Query(default=None, description="Include only these verticals"),
    exclude: list[str] | None = Query(default=None, description="Exclude these verticals"),
):
    """Get SMG brand links grouped by vertical."""
    if include and exclude:
        raise HTTPException(
            status_code=400, detail="Cannot use both 'include' and 'exclude'"
        )

    return scrape_brands(include=include, exclude=exclude)
