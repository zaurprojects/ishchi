import sqlite3
from pathlib import Path


def save_new_jobs(jobs):
    Path("data").mkdir(exist_ok=True)
    conn = sqlite3.connect("data/ishchi.db")

    conn.execute("""
        CREATE TABLE IF NOT EXISTS vacancies (
            url TEXT PRIMARY KEY,
            title TEXT,
            company TEXT,
            city TEXT
        )
    """)

    new_jobs = []
    for job in jobs:
        cursor = conn.execute(
            "INSERT OR IGNORE INTO vacancies (url, title, company, city) VALUES (?, ?, ?, ?)",
            (job.url, job.title, job.company, job.city)
        )
        if cursor.rowcount == 1:
            new_jobs.append(job)

    conn.commit()
    conn.close()
    return new_jobs