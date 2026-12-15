# ishchi

A tool for collecting job vacancies from Azerbaijani job sites and making them easy to apply to and manage.

It is often a struggle to find vacancies across various sites, so this tool gives a handy way to do it: a clean look, and every vacancy one click away from applying. A refresh button brings any newly published ones.

![screenshot](docs/screenshot.png)

## How to run

    py -m venv .venv
    .venv\Scripts\activate
    pip install -r requirements.txt
    python -m ishchi.web

Then open http://127.0.0.1:5000 and click the button.

For Telegram alerts, add a `.env` file with `TELEGRAM_TOKEN` and `TELEGRAM_CHAT_ID`.

## What's next

More job sites, and an application tracker.