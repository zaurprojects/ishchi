import requests

from ishchi.models import Vacancy


def search_jobsearch(word):
    response = requests.get(
        "https://jobsearch.az/api-az/vacancies-az",
        params={"hl": "az", "q": word},
        headers={"X-Requested-With": "XMLHttpRequest", "User-Agent": "Mozilla/5.0"},
    )
    if response.status_code != 200 or not response.text.strip().startswith("{"):
        raise ValueError(f"got status {response.status_code}: {response.text[:150]}")
    data = response.json()

    found = []
    for item in data["items"]:
        title = item["title"]
        company = item["company"]["title"] if item.get("company") else ""
        url = "https://jobsearch.az/vacancies/" + item["slug"]
        found.append(Vacancy(title, company, "", url))

    return found


if __name__ == "__main__":
    for job in search_jobsearch("data"):
        print(job.title, "|", job.company, "|", job.url)