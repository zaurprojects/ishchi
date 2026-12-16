import time

from ishchi.filters import matches
from ishchi.glorri import search_glorri
from ishchi.notify import send_telegram
from ishchi.storage import save_new_jobs
from ishchi.hellojob import search_hellojob
from ishchi.jobsearch import search_jobsearch

search_words = ["data", "analitik", "sql", "python"]
keywords = ["data", "analitik", "analyst", "sql", "python", "etl", "məlumat", "verilənlər"]
exclude = ["maliyyə", "biznes", "senior", "aparıcı", "böyük", "baş", "insan resursları"]

jobs = []
seen = set()

def run():
    for word in search_words:
        print("Searching:", word)
        for job in search_glorri(word) + search_hellojob(word) + search_jobsearch(word):
            if job.url not in seen:
                seen.add(job.url)
                jobs.append(job)
        time.sleep(2)

    new_jobs = save_new_jobs(jobs)

    for_you = []
    for job in new_jobs:
        if matches(job.title, keywords, exclude):
            print("NEW:", job.title, "|", job.company, "|", job.city)
            for_you.append(job)

    send_telegram(for_you)
    print("Found:", len(jobs), "| New:", len(new_jobs), "| For you:", len(for_you))
    return for_you


if __name__ == "__main__":
    run()