FROM python:3.13-bookworm

WORKDIR /app

COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

COPY scrapy.cfg .
COPY library/ ./library/

CMD ["scrapy", "crawl", "laguna", "-o", "books.csv"]
