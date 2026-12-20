import logging
import time
from datetime import datetime
from pathlib import Path

from ishchi.filters import matches
from ishchi.glorri import search_glorri
from ishchi.hellojob import search_hellojob
from ishchi.jobsearch import search_jobsearch
from ishchi.notify import send_telegram
from ishchi.storage import save_new_jobs

Path("logs").mkdir(exist_ok=True)
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)-7s | %(message)s",
    handlers=[
        logging.StreamHandler(),
        logging.FileHandler("logs/ishchi.log", encoding="utf-8"),
    ],
)
log = logging.getLogger("ishchi")

search_words = ["data", "analitik", "mühəndis", "engineer", "analytics", "sql", "python"]
keywords = ["data", "analitik", "analyst", "sql", "python", "etl", "məlumat", "verilənlər"]
exclude = ["maliyyə", "biznes", "senior", "aparıcı", "böyük"]


def run():
    log.info("Run started")

    jobs = []
    seen = set()
    sources = [search_glorri, search_hellojob]      # jobsearch.az now requires a guest token

    for word in search_words:
        log.info(f"Searching: {word}")
        for search in sources:
            try:
                results = search(word)
            except Exception as error:
                log.warning(f"Problem with {search.__name__}: {error}")
                continue
            for job in results:
                if job.url not in seen:
                    seen.add(job.url)
                    jobs.append(job)
        time.sleep(2)

    new_jobs = save_new_jobs(jobs)

    for_you = []
    for job in new_jobs:
        if matches(job.title, keywords, exclude):
            log.info(f"NEW: {job.title} | {job.company}")
            for_you.append(job)

    send_telegram(for_you)
    log.info(f"Found: {len(jobs)} | New: {len(new_jobs)} | For you: {len(for_you)}")
    return for_you


if __name__ == "__main__":
    run()