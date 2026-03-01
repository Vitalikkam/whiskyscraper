# whiskyscraper/spiders/debug_spider.py
import scrapy

class DebugSpider(scrapy.Spider):
    name = 'debug'
    
    def start_requests(self):
        url = 'https://www.whiskyshop.com/scotch-whisky/all?item_availability=In+Stock'
        
        # Try with minimal headers first
        headers = {
            'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7)'
        }
        
        yield scrapy.Request(
            url=url,
            headers=headers,
            callback=self.parse,
            meta={'dont_redirect': True}  # Don't follow redirects
        )
    
    def parse(self, response):
        self.logger.info(f"Status: {response.status}")
        self.logger.info(f"URL: {response.url}")
        
        # Save the response for inspection
        with open('debug_response.html', 'w', encoding='utf-8') as f:
            f.write(response.text[:2000])  # First 2000 chars
        
        # If we get blocked, show the blocking page
        if response.status == 403:
            self.logger.error("Got 403! Response preview:")
            self.logger.error(response.text[:500])