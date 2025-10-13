from playwright.sync_api import sync_playwright
from playwright._impl._errors import Error as PlaywrightError, TimeoutError as PlaywrightTimeoutError
from tenacity import retry, stop_after_attempt, wait_exponential, retry_if_exception_type


@retry(
    stop=stop_after_attempt(3),
    wait=wait_exponential(multiplier=1, min=2, max=10),
    retry=retry_if_exception_type((PlaywrightError, PlaywrightTimeoutError)),
)
def scrape_careers(include: list[str] | None = None, exclude: list[str] | None = None):
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        page.goto("https://swissmarketplace.group/career/")
        page.wait_for_selector("//table[@class='srJobList']")

        rows = page.locator("//table[@class='srJobList']//tr").all()

        data = {}
        for row in rows:
            title = row.locator("xpath=.//td[@class='srJobListJobTitle']").inner_text().strip()
            location = row.locator("xpath=.//spl-job-location").get_attribute("formattedaddress")

            if location not in data:
                data[location] = []

            data[location].append(title)

        browser.close()

        if include:
            data = {k: v for k, v in data.items() if k in include}
        elif exclude:
            data = {k: v for k, v in data.items() if k not in exclude}

        return data
