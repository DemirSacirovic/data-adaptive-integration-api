from fastapi import APIRouter, HTTPException, Query

from .schemas import CareersResponse
from .service import scrape_careers

router = APIRouter(prefix="/careers", tags=["careers"])


@router.get("/", response_model=CareersResponse)
def get_careers(
    include: list[str] | None = Query(default=None, description="Include only these locations"),
    exclude: list[str] | None = Query(default=None, description="Exclude these locations"),
):
    """Get SMG job postings grouped by location."""
    if include and exclude:
        raise HTTPException(status_code=400, detail="Cannot use both 'include' and 'exclude'")

    return scrape_careers(include=include, exclude=exclude)
