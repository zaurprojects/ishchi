import time
from dataclasses import dataclass

import requests
from bs4 import BeautifulSoup


@dataclass
class Vacancy:
    title: str
    company: str
    city: str
    url: str


def search_glorri(word):
    response = requests.get("https://jobs.glorri.az", params={"keyword": word})
    soup = BeautifulSoup(response.text, "html.parser")

    found = []
    for link in soup.find_all("a", href=True):
        href = link["href"]
        if "/vacancies/" not in href:
            continue

        url = "https://jobs.glorri.az" + href.split("?")[0]
        h3 = link.find("h3") or link.find_previous("h3")
        title = h3.get_text(strip=True)
        next_line = h3.find_next("p").get_text(" ", strip=True)

        if "●" in next_line:
            company, city = next_line.split("●")
        else:
            city = next_line
            company = h3.find_previous("p").get_text(" ", strip=True).split("●")[0]

        found.append(Vacancy(title, company.strip(), city.strip(), url))

    return found

search_words = ["data", "analitik", "sql", "python"]

jobs = []
seen = set()

for word in search_words:
    print("Searching:", word)
    for job in search_glorri(word):
        if job.url not in seen:
            seen.add(job.url)
            jobs.append(job)
    time.sleep(2)

for job in jobs:
    print(job.title, "|", job.company, "|", job.city)

print("Total jobs:", len(jobs))