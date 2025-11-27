# Data Adaptive Integration API

Production-ready web scraping solution demonstrating **adaptive data extraction** across different content types - from static HTML to JavaScript-rendered pages.

## Overview

This project showcases enterprise-grade data integration patterns, handling multiple data sources with the right tool for each job:

- **Static Content**: Fast, lightweight extraction using requests + BeautifulSoup
- **Dynamic Content**: Full browser automation with Playwright for JavaScript-rendered pages

## Projects

| Project | Description | Stack |
|---------|-------------|-------|
| [**marketplace/**](./marketplace/) | REST API for extracting brand portfolios and career listings | FastAPI, BeautifulSoup, Playwright |
| [**library/**](./library/) | High-performance catalog scraper | Scrapy |

## Technical Architecture

### Adaptive Scraping Strategy

```
┌─────────────────────────────────────────────────────────────┐
│              Data Adaptive Integration API                  │
├─────────────────────────────────────────────────────────────┤
│  Static Content              │  Dynamic Content             │
│  ─────────────               │  ───────────────             │
│  requests + BeautifulSoup    │  Playwright + Chromium       │
│  Fast, low overhead          │  Full browser automation     │
│  ~100ms response time        │  Handles JS rendering        │
└─────────────────────────────────────────────────────────────┘
```

### Why "Adaptive"?

Different data sources require different approaches:

| Content Type | Challenge | Solution |
|--------------|-----------|----------|
| Static HTML | Simple, fast access needed | BeautifulSoup - lightweight parsing |
| JS-Rendered | Content loads dynamically | Playwright - real browser execution |
| Paginated | Large datasets | Scrapy - built-in pagination handling |

## Key Features

- **RESTful API** with automatic OpenAPI documentation
- **Filtering Support** - Include/exclude query parameters
- **Comprehensive Testing** - Mocked dependencies for reliable CI
- **Docker-Ready** - Production containers with all dependencies
- **Modular Architecture** - Separate routers, services, and schemas

## Quick Start

### Marketplace API (FastAPI)

```bash
cd marketplace
pip install -r src/requirements.txt
playwright install chromium

uvicorn src.main:app --reload
# API docs: http://localhost:8000/docs
```

### Library Scraper (Scrapy)

```bash
cd library
pip install -r requirements.txt

scrapy crawl laguna -o data.csv
# Output: ~7,500 items in ~10 minutes
```

### Docker Deployment

```bash
# Marketplace API
cd marketplace
docker build -t integration-api .
docker run -it --rm --ipc=host -p 8000:8000 integration-api

# Library Scraper
cd library
docker build -t catalog-scraper .
docker run -v $(pwd):/app catalog-scraper
```

## API Endpoints

### Brands Endpoint
```http
GET /brands/?include=Real Estate&exclude=Automotive
```
Returns brand URLs grouped by business vertical.

### Careers Endpoint
```http
GET /careers/?include=Zürich, Switzerland
```
Returns job postings grouped by location.

## Technology Stack

| Category | Technologies |
|----------|--------------|
| **Frameworks** | FastAPI, Scrapy |
| **Scraping** | BeautifulSoup4, Playwright, XPath |
| **Validation** | Pydantic |
| **Testing** | pytest, responses, pytest-mock |
| **Containerization** | Docker |
| **Documentation** | Swagger/OpenAPI, Postman |

## Architecture Decisions

| Decision | Rationale |
|----------|-----------|
| **Adaptive scraping** | Static content doesn't need browser overhead; JS-rendered content requires it |
| **XPath over CSS** | More explicit, better for complex nested structures |
| **Service layer filtering** | Business logic separated from API routing |
| **Mock-based testing** | Fast, reliable tests without external dependencies |
| **Docker-first** | Consistent environments, especially for Playwright |

## Project Structure

```
data-adaptive-integration-api/
├── marketplace/              # FastAPI scraping API
│   ├── src/
│   │   ├── main.py          # Application entry point
│   │   ├── brands/          # Static HTML scraping module
│   │   └── careers/         # JS-rendered scraping module
│   ├── tests/               # Comprehensive test suite
│   ├── Dockerfile
│   └── postman_collection.json
│
└── library/                  # Scrapy spider
    ├── library/
    │   └── spiders/         # Spider implementations
    ├── Dockerfile
    └── scrapy.cfg
```

## Testing

```bash
# API tests with mocked responses
cd marketplace
pytest tests/ -v

# Scraper verification
cd library
scrapy crawl laguna -s CLOSESPIDER_PAGECOUNT=5 -o sample.csv
```

## Performance

| Component | Metric |
|-----------|--------|
| Brands endpoint | ~200ms (static HTML) |
| Careers endpoint | ~3s (browser startup + render) |
| Catalog scraper | ~7,500 items in 10-15 min @ 8 req/sec |

## Use Cases

This architecture pattern is applicable to:

- **Provider Integrations** - Hotel, flight, or booking platforms
- **Market Intelligence** - Competitor pricing and availability
- **Content Aggregation** - Multi-source data consolidation
- **Job Board Integration** - Career listing aggregation

## Author

**Demir Sacirovic** - Backend Developer specializing in Python, API Development, and Data Integration
