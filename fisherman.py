import requests
from bs4 import BeautifulSoup

url = "https://jobs.glorri.az"
response = requests.get(url)

soup = BeautifulSoup(response.text, "html.parser")

seen = set()

for link in soup.find_all("a", href=True):
    href = link["href"]

    if "/vacancies/" not in href:
        continue

    url = "https://jobs.glorri.az" + href.split("?")[0]

    if url in seen:
        continue
    seen.add(url)

    h3 = link.find("h3") or link.find_previous("h3")
    title = h3.get_text(strip=True)
    next_line = h3.find_next("p").get_text(" ", strip=True)

    if "●" in next_line:
        company, city = next_line.split("●")
    else:
        city = next_line
        company = h3.find_previous("p").get_text(" ", strip=True).split("●")[0]

    print(title, "|", company.strip(), "|", city.strip(), "|", url)

print("Total jobs:", len(seen))