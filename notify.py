import os

import requests
from dotenv import load_dotenv

load_dotenv()


def send_telegram(jobs):
    if not jobs:
        return

    token = os.getenv("TELEGRAM_TOKEN")
    chat_id = os.getenv("TELEGRAM_CHAT_ID")

    text = f"ishchi: {len(jobs)} new jobs\n\n"
    for job in jobs:
        text += f"{job.title}\n{job.company} · {job.city}\n{job.url}\n\n"

    requests.post(
        f"https://api.telegram.org/bot{token}/sendMessage",
        data={"chat_id": chat_id, "text": text, "disable_web_page_preview": True},
    )