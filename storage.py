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
            city TEXT,
            is_new INTEGER DEFAULT 1,
            hidden INTEGER DEFAULT 0
        )
    """)
    conn.execute("UPDATE vacancies SET is_new = 0")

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

def get_all_jobs():
    if not Path("data/ishchi.db").exists():
        return []
    conn = sqlite3.connect("data/ishchi.db")
    rows = conn.execute(
        "SELECT title, company, city, url, is_new, hidden FROM vacancies ORDER BY rowid DESC"
    ).fetchall()
    conn.close()
    return rows

def set_hidden(url, value):
    conn = sqlite3.connect("data/ishchi.db")
    conn.execute("UPDATE vacancies SET hidden = ? WHERE url = ?", (value, url))
    conn.commit()
    conn.close()