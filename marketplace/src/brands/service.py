import requests
from bs4 import BeautifulSoup
from tenacity import retry, stop_after_attempt, wait_exponential, retry_if_exception_type


@retry(
    stop=stop_after_attempt(3),
    wait=wait_exponential(multiplier=1, min=2, max=10),
    retry=retry_if_exception_type((requests.exceptions.RequestException, requests.exceptions.Timeout)),
)
def scrape_brands(include: list[str] | None = None, exclude: list[str] | None = None):
    response = requests.get("https://swissmarketplace.group")
    soup = BeautifulSoup(response.text, "html.parser")

    meet_section = soup.find("div", class_="wp-block-uagb-advanced-heading", string="Meet our Brands")

    if not meet_section:
        raise ValueError("Page is broken!")

    categories_headings = meet_section.find_next("div")

    if not categories_headings:
        raise ValueError("Page is broken!")

    categories = categories_headings.find_all("div", class_="portfolio-headings")

    data = {}

    for category in categories:
        brand_text = category.get_text(" ")

        data[brand_text] = []

        brands = category.parent.find_all("div", class_="wp-block-uagb-image")

        for brand in brands:
            brand_link = brand.find("figure").find("a")["href"]
            data[brand_text].append(brand_link)

    if include:
        data = {k: v for k, v in data.items() if k in include}
    elif exclude:
        data = {k: v for k, v in data.items() if k not in exclude}

    return data
