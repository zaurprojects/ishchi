import requests
from bs4 import BeautifulSoup

from ishchi.models import Vacancy


def search_hellojob(word):
    response = requests.get("https://www.hellojob.az/vakansiyalar", params={"search": word})
    soup = BeautifulSoup(response.text, "html.parser")

    found = []
    for link in soup.find_all("a", href=True):
        if "/vakansiya/" not in link["href"]:
            continue
        h2 = link.find("h2")
        if h2 is None:
            continue
        company = h2.parent.find_next_sibling()
        company_name = company.get_text(strip=True) if company else ""
        found.append(Vacancy(h2.get_text(strip=True), company_name, "", link["href"]))

    return found


if __name__ == "__main__":
    for job in search_hellojob("data"):
        print(job.title, "|", job.company, "|", job.url)