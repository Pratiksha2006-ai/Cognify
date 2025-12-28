import requests
from bs4 import BeautifulSoup

url = "https://example.com"

r = requests.get(url)

soup = BeautifulSoup(r.text, "html.parser")

heading = soup.find("h1")

print("Heading:", heading.text)
