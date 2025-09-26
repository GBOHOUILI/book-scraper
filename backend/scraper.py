import httpx
from selectolax.parser import HTMLParser
import re

def scrape_books(pages=1):
    books = []
    base_url = "https://books.toscrape.com"
    
    for page in range(1, min(pages + 1, 51)):  # Limiter à 50 pages max
        url = base_url if page == 1 else f"{base_url}/catalogue/page-{page}.html"
        
        try:
            response = httpx.get(url, timeout=30.0)
            response.raise_for_status()
            parser = HTMLParser(response.text)
            
            book_elements = parser.css('article.product_pod')
            
            for book in book_elements:
                title = book.css_first('h3 a').attrs.get('title')
                price_text = book.css_first('.price_color').text().replace('£', '')
                price = float(price_text)
                availability = book.css_first('.availability').text().strip()
                rating = book.css_first('.star-rating').attrs.get('class').split()[-1]
                image_url = base_url + book.css_first('img').attrs.get('src').replace('..', '')
                
                books.append({
                    'title': title,
                    'price': price,
                    'availability': availability,
                    'rating': rating,
                    'image_url': image_url
                })
            
            print(f"Page {page} scraped: {len(book_elements)} books")
            
        except Exception as e:
            print(f"Error scraping page {page}: {str(e)}")
            continue
    
    return books

if __name__ == "__main__":
    books = scrape_books(pages=2)  # Tester avec 2 pages
    print(f"Total books found: {len(books)}")
    for book in books[:5]:  # Afficher les 5 premiers
        print(book)