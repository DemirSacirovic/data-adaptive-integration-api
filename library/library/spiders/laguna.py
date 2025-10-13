import scrapy


class LagunaSpider(scrapy.Spider):
    name = "laguna"
    allowed_domains = ["laguna.rs"]
    start_urls = ["https://laguna.rs/s_laguna_knjige_spisak_naslova.html"]

    def parse(self, response):
        genres = response.xpath('//div[@class="zanrovi"]/a[following-sibling::br]')

        for genre in genres:
            genre_name = genre.xpath("text()").get()
            url = genre.xpath("@href").get()

            yield response.follow(url, self.parse_genre, meta={"genre": genre_name})

    def parse_genre(self, response):
        genre = response.meta["genre"]
        books = response.xpath('//div[@id="spisak-knjiga-knjige"]//div[@class="podaci"]')

        for book in books:
            title = book.xpath('a[@class="naslov"]/text()').get()
            image_url = book.xpath('../div[@class="knjiga_img"]/a/img/@src').get()

            author_links = book.xpath('a[@class="pisac"]/following-sibling::a/text()').getall()
            if author_links:
                author = ", ".join(author_links)
            else:
                author = book.xpath('a[@class="pisac"]/text()').get()

            yield {
                "book_title": title,
                "book_author": author,
                "book_genre": genre,
                "book_cover_image_link": response.urljoin(image_url),
            }

        next_page = response.xpath('//a[@class="sledeca"]/@href').get()
        if next_page:
            yield response.follow(next_page, self.parse_genre, meta=response.meta)
