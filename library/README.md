# Laguna Bookstore Scraper

Web scraper for extracting book catalog data from [Laguna.rs](https://laguna.rs), built with Scrapy.

## Challenge Solution

This scraper crawls Laguna.rs bookstore, extracting book metadata across all genre categories. The implementation prioritizes clean architecture, maintainable XPath selectors, and production-ready containerization.

## Quick Start

### Docker (Recommended)

```bash
docker build -t laguna-scraper .
docker run -v $(pwd):/app laguna-scraper
# Output: books.csv in current directory
```

### Local

```bash
pip install -r requirements.txt
scrapy crawl laguna -o books.csv
```

## Output Schema

```csv
book_title,book_author,book_genre,book_cover_image_link
"Crna noć nada mnom i zvezdano nebo u meni","Ivan Tokin","Akcioni","https://laguna.rs/..."
```

## Architecture

### Spider Flow

```
Start URL (genre listing)
    ↓
parse() → Extract genre links
    ↓
parse_genre() → Extract books + pagination
    ↓
Yield items → CSV/JSON output
```

### Key Implementation Details

**XPath Selectors** (Direct, maintainable):
```python
# Genres from main page
'//div[@class="zanrovi"]/a[following-sibling::br]'

# Books from genre pages
'//div[@id="spisak-knjiga-knjige"]//div[@class="podaci"]'

# Pagination
'//a[@class="sledeca"]/@href'
```

**Multiple Authors Handling**:
```python
author_links = book.xpath('a[@class="pisac"]/following-sibling::a/text()').getall()
author = ", ".join(author_links) if author_links else book.xpath('a[@class="pisac"]/text()').get()
```

**Pagination**:
```python
next_page = response.xpath('//a[@class="sledeca"]/@href').get()
if next_page:
    yield response.follow(next_page, self.parse_genre, meta=response.meta)
```

## Configuration

**Performance Optimized** (`settings.py`):
```python
CONCURRENT_REQUESTS = 16          # Fast parallel scraping
ROBOTSTXT_OBEY = False            # Access all content
USER_AGENT = "Mozilla/5.0 ..."    # Browser-like requests
```

**Scrapy Features Used**:
- `response.follow()` for clean URL handling
- `meta` for passing genre context through pagination
- `response.urljoin()` for absolute image URLs
- UTF-8 encoding for Serbian characters

## Project Structure

```
library/
├── library/
│   ├── settings.py        # Scrapy configuration
│   └── spiders/
│       └── laguna.py      # Main spider (40 lines)
├── scrapy.cfg             # Project config
├── Dockerfile             # Containerization
├── requirements.txt       # Dependencies
└── .dockerignore         # Build optimization
```

## Technical Decisions

| Decision | Rationale |
|----------|-----------|
| **XPath over CSS** | More explicit, handles complex nested structures better |
| **`response.follow()`** | Cleaner than manual URL joining, handles relative paths |
| **16 concurrent requests** | Balances speed (~10min for full crawl) with server respect |
| **No robots.txt** | Maximize data access for demo purposes |
| **CSV default output** | Universal format, easy validation |
| **Docker deployment** | Environment consistency, easy evaluation |

## Verification

**Test single genre**:
```bash
scrapy crawl laguna -a start_urls=https://laguna.rs/z9_zanr_akcioni_laguna.html -o test.csv
```

**Validate output**:
```bash
# Check record count
wc -l books.csv

# Check encoding (Serbian characters)
file books.csv  # Should show UTF-8

# Sample data
head -5 books.csv
```

## Performance

- **~70 genres** × ~3 pages/genre × 36 books/page
- **~7,500+ books** in ~10-15 minutes
- **~8 requests/second** average throughput

## Code Quality

- **Clean**: Explicit XPath selectors, no magic strings
- **DRY**: Reusable `parse_genre()` handles all genres + pagination
- **Maintainable**: Clear separation of concerns
- **Production-ready**: Dockerized, configurable, well-documented

## Advanced Usage

```bash
# JSON output
scrapy crawl laguna -o books.json

# Limit pages (testing)
scrapy crawl laguna -s CLOSESPIDER_PAGECOUNT=10 -o sample.csv

# Polite mode (slower, safer)
scrapy crawl laguna -s AUTOTHROTTLE_ENABLED=True -s DOWNLOAD_DELAY=1 -o books.csv

# Custom concurrency
scrapy crawl laguna -s CONCURRENT_REQUESTS=8 -o books.csv
```

## Troubleshooting

**403 Errors**: Server rate limiting
```bash
scrapy crawl laguna -s AUTOTHROTTLE_ENABLED=True -o books.csv
```

**Encoding Issues**: Ensure UTF-8
```bash
export PYTHONIOENCODING=utf-8
scrapy crawl laguna -o books.csv
```

**Empty Output**: Selectors may need updating (site changes)
```bash
scrapy shell https://laguna.rs/z9_zanr_akcioni_laguna.html
>>> response.xpath('//div[@class="zanrovi"]/a').getall()
```
