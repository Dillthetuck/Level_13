# Represents one book scraped from the website.
class Book:

    # Runs when a new Book object is created.
    def __init__(
        self,
        title,
        price,
        rating,
        availability,
        category,
        url
    ):
        self.title = title
        self.price = price
        self.rating = rating
        self.availability = availability
        self.category = category
        self.url = url

    # Determines whether the book costs less than
    # or equal to a given price.
    def is_affordable(self, maximum_price):
        return self.price <= maximum_price

    # Converts the Book object into a dictionary.
    # Pandas will use these dictionaries to create rows.
    def to_dictionary(self):
        return {
            "Title": self.title,
            "Price": self.price,
            "Rating": self.rating,
            "Availability": self.availability,
            "Category": self.category,
            "URL": self.url
        }