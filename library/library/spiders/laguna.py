import scrapy


class LagunaSpider(scrapy.Spider):
    name = "laguna"
    allowed_domains = ["laguna.rs"]
    start_urls = ["https://laguna.rs"]

    def parse(self, response):
        pass
