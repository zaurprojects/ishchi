import time

from glorri import search_glorri
from storage import save_new_jobs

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

new_jobs = save_new_jobs(jobs)

for job in jobs:
    print("NEW:", job.title, "|", job.company, "|", job.city)

print("Found:", len(jobs), "| New:", len(new_jobs))