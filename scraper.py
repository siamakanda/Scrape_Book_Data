# Import libraries
import csv
import requests
from bs4 import BeautifulSoup

# Declare of all
rating_map = {'One': 1, 'Two': 2, 'Three': 3, 'Four': 4, 'Five': 5}
all_books = []
base_url = 'http://books.toscrape.com/catalogue/'

# All Page Automation
for page_number in range(1, 60):
    url = f"{base_url}page-{page_number}.html"
    print('Current Dynamically Built Link:', url)
    
    try:
        # Requests - Getting HTML & Storing it on 'response'
        response = requests.get(url)
        response.raise_for_status()
        html_content = response.text

        # Parse the HTML Content
        soup = BeautifulSoup(html_content, 'html.parser')

        # Getting All Books on a Object
        books = soup.find_all('article', class_="product_pod")

        # Loop on all books found on the page.
        for i in books:
            # Title
            title_element = i.find('h3').find('a')
            title = title_element.get('title')
            # Price
            price_element = i.find('p', class_="price_color")
            price = price_element.text
            cleaned_price = float(price.replace('Â£', ''))
            # Review
            rating_element = i.find('p', class_="star-rating")
            rating_word = rating_element.get('class')[1]
            rating_cleaned = rating_map[rating_word]
            # Stock
            stock_element = i.find('p', class_="instock availability")
            stock = str(stock_element.text).strip()
            
            # Writing Data on Dic
            book_info = {
                'title': title,
                'price': cleaned_price,
                'rating': rating_cleaned,
                'stock': stock
            }
            all_books.append(book_info)
            #End of Loop
    except requests.exceptions.HTTPError as e:
        print(f"Error: Page {page_number} not found. Stopping scraper.")
        break
    
# Storing Data on csv file.
fileName = 'scraper_data.csv'
fields = ['title', 'price', 'rating', 'stock']

with open(fileName, 'w', newline='', encoding='utf-8') as csvfile:
    # Create a DictWriter Object
    writer = csv.DictWriter(csvfile, fieldnames=fields)
    writer.writeheader()
    writer.writerows(all_books)
    print(f"Data has been successfully saved to {fileName}")