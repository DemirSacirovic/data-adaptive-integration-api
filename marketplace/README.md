# SMG Scraping API

RESTful API for scraping Swiss Marketplace Group (SMG) brand portfolio and career opportunities.

## Overview

This API provides two endpoints that scrape public data from SMG's website using appropriate scraping techniques based on content rendering:

- **Brands**: Scrapes brand portfolio organized by vertical categories (static HTML)
- **Careers**: Scrapes job postings grouped by location (JavaScript-rendered content)

## Technical Architecture

### Scraping Strategy

The project employs **two different scraping approaches** based on content characteristics:

| Endpoint | Method | Reason |
|----------|--------|--------|
| `/brands/` | requests + BeautifulSoup | Static HTML content, lightweight and fast |
| `/careers/` | Playwright (Chromium) | JavaScript-rendered SmartRecruiters widget requires browser automation |

### Project Structure

```
marketplace/
├── src/
│   ├── main.py                 # FastAPI application entry point
│   ├── brands/
│   │   ├── router.py           # API endpoint definition
│   │   ├── service.py          # Scraping logic
│   │   └── schemas.py          # Pydantic response models
│   ├── careers/
│   │   ├── router.py           # API endpoint definition
│   │   ├── service.py          # Playwright scraping logic
│   │   └── schemas.py          # Pydantic response models
│   └── requirements.txt
├── tests/
│   ├── conftest.py             # Pytest fixtures with mocks
│   ├── test_brands.py          # Brands endpoint tests
│   └── test_careers.py         # Careers endpoint tests
├── Dockerfile                  # Production-ready container
└── postman_collection.json     # API testing collection
```

## API Endpoints

### Health Check

```http
GET /
```

Returns API health status.

### Get Brands

```http
GET /brands/?include={vertical}&exclude={vertical}
```

Returns brand URLs grouped by business vertical.

**Query Parameters:**
- `include` (optional): Include only specified verticals (e.g., `Real Estate`, `Automotive`)
- `exclude` (optional): Exclude specified verticals
- **Note**: Cannot use both `include` and `exclude` simultaneously

**Response Format:**
```json
{
  "Real Estate": [
    "https://www.immoscout24.ch/en",
    "https://flatfox.ch/c/en/"
  ],
  "Automotive": [
    "https://www.autoscout24.ch/de"
  ]
}
```

### Get Careers

```http
GET /careers/?include={location}&exclude={location}
```

Returns job postings grouped by location.

**Query Parameters:**
- `include` (optional): Include only specified locations (e.g., `Zürich, Switzerland`)
- `exclude` (optional): Exclude specified locations
- **Note**: Cannot use both `include` and `exclude` simultaneously

**Response Format:**
```json
{
  "Zürich, Switzerland": [
    "Senior Backend Engineer",
    "Frontend Developer"
  ],
  "Belgrade, Serbia": [
    "Data Scientist"
  ]
}
```

## Setup & Installation

### Local Development

**Prerequisites:**
- Python 3.13+
- pip

**Install dependencies:**
```bash
pip install -r src/requirements.txt
playwright install chromium
playwright install-deps chromium
```

**Run server:**
```bash
uvicorn src.main:app --reload
```

API available at `http://localhost:8000`

Interactive docs at `http://localhost:8000/docs`

### Docker

**Build:**
```bash
docker build -t smg-api .
```

**Run:**
```bash
docker run -it --rm --ipc=host -p 8000:8000 smg-api
```

**Flags explained:**
- `--ipc=host`: Prevents Chromium memory issues
- `-p 8000:8000`: Maps container port to host

## Testing

Tests use mocking to avoid external dependencies:
- **Brands**: HTTP responses mocked with `responses` library
- **Careers**: Playwright browser automation mocked with `pytest-mock`

**Run tests:**
```bash
pytest tests/ -v
```

**Test coverage includes:**
- All endpoint responses
- Include/exclude filtering
- Validation logic (mutual exclusion)
- Error handling

## Technical Stack

- **FastAPI** - Modern async web framework
- **BeautifulSoup4** - HTML parsing for static content
- **Playwright** - Browser automation for JavaScript-rendered content
- **Pydantic** - Response validation and serialization
- **pytest** - Testing framework with fixtures and mocks
- **Docker** - Containerization with Playwright support

## Key Design Decisions

1. **Dual Scraping Approach**: Different tools for different content types optimizes performance and reliability
2. **Filtering at Service Layer**: Business logic separated from API layer
3. **Explicit XPath Selectors**: Careers scraping uses precise XPath for reliability
4. **Docker-First**: Playwright dependencies pre-installed for consistent environments
5. **Mock-Based Testing**: Tests run fast without external dependencies

## API Documentation

- **Interactive Docs**: Available at `/docs` (Swagger UI)
- **Postman Collection**: Included in `postman_collection.json`
