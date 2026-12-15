import html

from flask import Flask, redirect, request

from filters import matches
from main import exclude, keywords, run
from storage import get_all_jobs

app = Flask(__name__)
last_new = set()


@app.route("/")
def home():
    message = ""
    new_count = request.args.get("new")
    if new_count == "0":
        message = "<p>No new jobs. Check again later.</p>"
    elif new_count:
        message = f"<p>{new_count} new jobs found!</p>"

    items = ""
    for title, company, city, url in get_all_jobs():
        if matches(title, keywords, exclude):
            badge = "<b>NEW</b> " if url in last_new else ""
            items += (
                f"<li>{badge}<a href='{url}' target='_blank'>{html.escape(title)}</a>"
                f" | {html.escape(company)}, {html.escape(city)}</li>"
            )

    button = (
        "<form method='post' action='/check'>"
        "<button>Check for new vacancies</button>"
        "</form>"
    )
    return f"<h1>ishchi</h1>{button}{message}<ul>{items}</ul>"


@app.route("/check", methods=["POST"])
def check():
    global last_new
    found = run()
    last_new = {job.url for job in found}
    return redirect(f"/?new={len(found)}")


if __name__ == "__main__":
    app.run(debug=True)