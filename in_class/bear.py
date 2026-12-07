import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin
import pandas as pd

from in_class.book import Book


# Begin on the first page of the website.
next_url = "https://books.toscrape.com/index.html"

# Keep track of the current page number.
page_number = 1

# Store every Book object from every page.
books = []


# Continue while another page exists.
while next_url is not None:

    print(f"Scraping page {page_number}...")

    # Save the URL currently being scraped.
    current_url = next_url


    # Download the current webpage.
    response = requests.get(
        current_url,
        timeout=10
    )

    # Stop if the request failed.
    response.raise_for_status()


    # Convert the HTML into a searchable object.
    soup = BeautifulSoup(
        response.text,
        "html.parser"
    )


    # Find every book card on the current page.
    book_cards = soup.select(
        "article.product_pod"
    )


    # Process every book on the current page.
    for card in book_cards:

        # Find the link containing the book title.
        title_link = card.select_one("h3 a")

        # Extract the title from the title attribute.
        title = title_link["title"]


        # Extract the price and convert it to a float.
        price_text = card.select_one(
            "p.price_color"
        ).get_text(strip=True)

        price = float(
            price_text.replace("£", "")
        )


        # Find the rating information.
        rating_element = card.select_one(
            "p.star-rating"
        )

        # The rating is stored as a CSS class.
        rating_word = next(
            class_name
            for class_name in rating_element["class"]
            if class_name != "star-rating"
        )


        # Convert the written rating into a number.
        rating_values = {
            "One": 1,
            "Two": 2,
            "Three": 3,
            "Four": 4,
            "Five": 5
        }

        rating = rating_values[rating_word]


        # Extract the availability text.
        availability = card.select_one(
            "p.instock.availability"
        ).get_text(
            " ",
            strip=True
        )


        # Convert the relative link into a complete URL.
        book_url = urljoin(
            current_url,
            title_link["href"]
        )


        # The home page contains books from many categories.
        # We are using this temporary value for now.
        category = "All Books"


        # Create a Book object.
        book = Book(
            title,
            price,
            rating,
            availability,
            category,
            book_url
        )


        # Add the Book object to the list.
        books.append(book)


    # Look for the Next link on the current page.
    next_link = soup.select_one(
        "li.next a"
    )


    # If a Next link exists, prepare to visit it.
    if next_link:

        next_url = urljoin(
            current_url,
            next_link["href"]
        )

        page_number += 1


    # If there is no Next link, scraping is complete.
    else:
        next_url = None


# Display a small preview of the objects created.
for book in books[:5]:
    print()
    print(f"Title: {book.title}")
    print(f"Price: £{book.price:.2f}")
    print(f"Rating: {book.rating}")
    print(f"Availability: {book.availability}")


# Convert each Book object into a dictionary.
book_data = []

for book in books:
    book_data.append(
        book.to_dictionary()
    )


# Create a Pandas DataFrame.
books_df = pd.DataFrame(book_data)


# Save all books to a CSV file.
books_df.to_csv(
    "books.csv",
    index=False
)


# Display a summary.
print()
print(f"Scraped {page_number} pages.")
print(f"Created {len(books)} Book objects.")
print("Saved the results to books.csv.")