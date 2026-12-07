import requests
from bs4 import BeautifulSoup
import pandas as pd

url = "https://books.toscrape.com/index.html"

response = requests.get(url, timeout=10)
response.raise_for_status()

soup = BeautifulSoup(response.text, "html.parser")
category_links = soup.select("ul.nav-list a")

# for link in category_links:
#     print(link.get_text(strip=True), link["href"])

category_names = []

for lin in category_links:
    category_name = lin.get_text(strip=True)
    category_names.append(category_name)

categories  = pd.DataFrame(category_names, columns=["Category Name"])

print(pd.head(categories))