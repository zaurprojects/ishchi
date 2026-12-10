import requests
from bs4 import BeautifulSoup

url = "https://jobs.glorri.az"
response = requests.get(url)

soup = BeautifulSoup(response.text, "html.parser")

titles = soup.find_all("h3")

for title in titles:
    print(title.get_text(strip=True))