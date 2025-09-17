# Book Scraper

This project contains a Python script to scrape book data from [http://books.toscrape.com/](http://books.toscrape.com/).


## Screenshot

![My First Webscraper Script.png](My%20First%20Webscraper%20Script.png)

## Description

The script navigates through the pages of the book catalog, extracts details for each book, and saves the information into a CSV file.

## Features

- Scrapes the following book details:
  - Title
  - Price
  - Star Rating
  - Stock Availability
- Handles pagination to scrape data from all available pages.
- Saves the scraped data into a `scraper_data.csv` file.

## Dependencies

The script requires the following Python libraries:

- `requests`
- `beautifulsoup4`

## Installation

1.  **Clone the repository:**
    ```bash
    git clone <repository-url>
    cd <repository-directory>
    ```

2.  **Create and activate a virtual environment (recommended):**
    ```bash
    python -m venv venv
    source venv/bin/activate  # On Windows, use `venv\Scripts\activate`
    ```

3.  **Install the dependencies from `requirement.txt`:**
    Make sure your `requirement.txt` file contains the following:
    ```
    requests
    beautifulsoup4
    ```
    Then run the command:
    ```bash
    pip install -r requirement.txt
    ```

## Usage

To run the scraper, simply execute the `scraper.py` script:

```bash
python scraper.py
```

The script will print the URL of each page it is scraping and, upon completion, will notify you that the data has been saved.

## Output

The scraped data is saved in `scraper_data.csv` with the following columns:

- `title`: The title of the book.
- `price`: The price of the book in pounds (£).
- `rating`: The star rating of the book (from 1 to 5).
- `stock`: The availability status of the book.
