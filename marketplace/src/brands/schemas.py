from pydantic import RootModel


class BrandsResponse(RootModel[dict[str, list[str]]]):
    """Response schema for brands endpoint.

    Returns brand URLs grouped by vertical category.
    Example:
    {
        "Real Estate": ["https://www.immoscout24.ch/en", "https://flatfox.ch/c/en/"],
        "Automotive": ["https://www.autoscout24.ch/de"]
    }
    """

    pass
