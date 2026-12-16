import sqlite3
from pathlib import Path
from ishchi.filters import normalize


def fingerprint(job):
    text = normalize(job.title + " " + job.company)
    return "".join(ch for ch in text if ch.isalnum)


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

    columns = [row[1] for row in conn.execute("PRAGMA table_info(vacancies)")]
    if "fingerprint" not in columns:
        conn.execute("ALTER TABLE vacancies ADD COLUMN fingerprint TEXT")

    new_jobs = []
    for job in jobs:
        fp = fingerprint(job)
        if conn.execute("SELECT 1 FROM vacancies WHERE fingerprint = ?", (fp,)).fetchone():
            continue
        cursor = conn.execute(
            "INSERT OR IGNORE INTO vacancies (url, title, company, city, fingerprint) VALUES (?, ?, ?, ?, ?)",
            (job.url, job.title, job.company, job.city, fp),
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