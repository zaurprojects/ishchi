import html

from flask import Flask

from filters import matches
from main import exclude, keywords
from storage import get_all_jobs

app = Flask(__name__)


@app.route("/")
def home():
    items = ""
    for title, company, city, url in get_all_jobs():
        if matches(title, keywords, exclude):
            items += (
                f"<li><a href='{url}' target='_blank'>{html.escape(title)}</a>"
                f" | {html.escape(company)}, {html.escape(city)}</li>"
            )
    return f"<h1>ishchi</h1><ul>{items}</ul>"


if __name__ == "__main__":
    app.run(debug=True)