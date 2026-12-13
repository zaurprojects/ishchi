import time

from glorri import search_glorri
from storage import save_new_jobs
from filters import matches

search_words = ["data", "analitik", "sql", "python"]
keywords = ["analitik", "analyst", "sql", "python", "etl", "məlumat", "verilənlər"]
exclude = ["maliyyə", "biznes", "senior", "aparıcı", "böyük"]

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

shown = 0
for job in jobs:
    if matches(job.title, keywords, exclude):
        print("NEW:", job.title, "|", job.company, "|", job.city)
        shown += 1

print("Found:", len(jobs), "| New:", len(new_jobs), "| For you:", shown)