import scrapy

class WhiskySpider(scrapy.Spider):
    name = 'whisky'
    
    def start_requests(self):
        """Override to add custom headers"""
        url = 'https://www.whiskyshop.com/scotch-whisky/all?item_availability=In+Stock'
        
        # Use the same headers that worked in debug spider
        headers = {
            'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7)'
        }
        
        yield scrapy.Request(url, headers=headers)
    
    def parse(self, response):
        # First, extract all products
        products = response.css('div.product-item-info')
        self.logger.info(f'Found {len(products)} products on page')
        
        for product in products:
            name_elem = product.css('a.product-item-link::text')
            price_elem = product.css('span.price::text')
            link_elem = product.css('a.product-item-link')
            
            # Extract and clean data
            name = name_elem.get()
            price = price_elem.get()
            link = link_elem.attrib.get('href') if link_elem else None
            
            # Clean up the data
            if name:
                name = name.strip()
            
            if price:
                price = price.replace('£', '').strip()
            else:
                price = "sold out"
            
            # Make link absolute if relative
            if link and not link.startswith('http'):
                link = response.urljoin(link)
            
            yield {
                'name': name,
                'price': price,
                'link': link
            }
        
        # Handle pagination - look for next page link OUTSIDE the product loop
        next_page = response.css('a.action.next::attr(href)').get()
        
        if next_page:
            self.logger.info(f'Found next page: {next_page}')
            # Make the URL absolute
            next_page_url = response.urljoin(next_page)
            yield scrapy.Request(
                next_page_url, 
                callback=self.parse,
                headers={'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7)'}
            )
        else:
            self.logger.info('No more pages found')