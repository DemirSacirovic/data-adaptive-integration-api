from pydantic import RootModel


class CareersResponse(RootModel[dict[str, list[str]]]):
    """Response schema for careers endpoint.

    Returns job titles grouped by location.
    Example:
    {
        "Zürich, Switzerland": ["Senior Product Manager", "Frontend React Engineer"],
        "Belgrade, Serbia": ["Senior Data Engineer", "Backend Engineer Go"]
    }
    """

    pass
