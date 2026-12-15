import html

from flask import Flask, redirect, request

from ishchi.filters import matches
from ishchi.main import exclude, keywords, run
from ishchi.storage import get_all_jobs, set_hidden

app = Flask(__name__)

SCRIPT = """
<script>
async function toggle(button, action) {
    await fetch(action, {method: "POST", body: new URLSearchParams({url: button.dataset.url})});
    button.closest("li").remove();
}
</script>
"""

STYLE = """
<style>
  body { margin: 0; font-family: system-ui, "Segoe UI", sans-serif; color: #111; background: #fff; }
  .band { border-bottom: 1px solid #e4e4e4; }
  .wrap { max-width: 900px; margin: 0 auto; padding: 24px; }
  .top { display: flex; justify-content: space-between; align-items: center; }
  h1 { margin: 0; font-size: 22px; }
  h2, summary { font-size: 16px; font-weight: 600; margin: 0 0 12px; cursor: pointer; }
  .check { padding: 8px 18px; border: 1px solid #111; border-radius: 999px; background: #fff; cursor: pointer; }
  .check:hover { background: #111; color: #fff; }
  .message { color: #777; margin: 12px 0 0; font-size: 14px; }
  ul { list-style: none; margin: 0; padding: 0; }
  li { display: flex; gap: 12px; padding: 10px 0; border-bottom: 1px solid #f0f0f0; font-size: 15px; }
  li:last-child { border-bottom: 0; }
  li a { color: #111; text-decoration: none; flex: 1; }
  li a:hover { text-decoration: underline; }
  .info { color: #777; }
  .new li a::before { content: "● "; color: #2e9d5b; }
  .toggle { border: 0; background: none; color: #999; cursor: pointer; }
  .toggle:hover { color: #111; text-decoration: underline; }
</style>
"""


def job_item(title, company, city, url, button_text, action):
    return (
        f"<li><a href='{url}' target='_blank'>{html.escape(title)}</a>"
        f"<span class='info'>{html.escape(company)} · {html.escape(city)}</span>"
        f"<button class='toggle' onclick=\"toggle(this, '{action}')\" data-url='{url}'>{button_text}</button></li>"
    )


@app.route("/")
def home():
    message = "Press the button to check for new vacancies."
    new_count = request.args.get("new")
    if new_count == "0":
        message = "No new jobs. Check again later."
    elif new_count:
        message = f"{new_count} new jobs found!"

    new_items, earlier_items, hidden_items = "", "", ""
    for title, company, city, url, is_new, hidden in get_all_jobs():
        if not matches(title, keywords, exclude):
            continue
        if hidden:
            hidden_items += job_item(title, company, city, url, "Unhide", "/unhide")
        elif is_new:
            new_items += job_item(title, company, city, url, "Hide", "/hide")
        else:
            earlier_items += job_item(title, company, city, url, "Hide", "/hide")

    return f"""<!DOCTYPE html>
<html><head><meta charset="utf-8"><title>ishchi</title>{STYLE}</head><body>
<header class="band"><div class="wrap">
  <div class="top">
    <h1>ishchi</h1>
    <form method="post" action="/check"><button class="check">Check for new vacancies</button></form>
  </div>
  <p class="message">{message}</p>
</div></header>
<section class="band"><div class="wrap">
  <h2>New</h2>
  <ul class="new">{new_items}</ul>
</div></section>
<section class="band"><details class="wrap">
  <summary>Earlier</summary>
  <ul>{earlier_items}</ul>
</details></section>
<section class="band"><details class="wrap">
  <summary>Hidden</summary>
  <ul>{hidden_items}</ul>
</details></section>
{SCRIPT}
</body></html>"""


@app.route("/check", methods=["POST"])
def check():
    found = run()
    return redirect(f"/?new={len(found)}")


@app.route("/hide", methods=["POST"])
def hide():
    set_hidden(request.form["url"], 1)
    return ""


@app.route("/unhide", methods=["POST"])
def unhide():
    set_hidden(request.form["url"], 0)
    return ""


if __name__ == "__main__":
    app.run(debug=True)