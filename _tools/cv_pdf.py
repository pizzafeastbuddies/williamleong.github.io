"""Build assets/pdf/William_Leong_CV.pdf from _data/cv.yml.

Layout follows the user's markdown CV template: name + contact line + avatar,
then Education, Experience, Projects, Certifications & Awards, Skills.
The phone number is left out on purpose (public file).

Usage (from the repo root):
    python _tools/cv_pdf.py            # writes _tools/cv.html and the PDF (needs Edge or Chrome)
    python _tools/cv_pdf.py --html     # only writes _tools/cv.html
"""

import html
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
SITE = "https://pizzafeastbuddies.github.io/williamleong.github.io/"
e = html.escape
MONTHS = "Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split()


def fmt_date(d):
    if d is None or d == "":
        return ""
    parts = str(d).split("-")
    if len(parts) >= 2 and parts[1].isdigit():
        return f"{MONTHS[int(parts[1]) - 1]} {parts[0]}"
    return str(d)


def span(a, b):
    a, b = fmt_date(a), fmt_date(b)
    if a and b and a != b:
        return f"{a} – {b}"
    return a or b


def entry_title(title, right):
    return f'<div class="entry-title"><h3>{title}</h3><p>{right}</p></div>'


def bullets(items):
    items = [i for i in (items or []) if i]
    return "<ul>" + "".join(f"<li>{e(str(i))}</li>" for i in items) + "</ul>" if items else ""


def section(icon, title, inner):
    return f'<h2><i class="{icon}"></i> {e(title)}</h2>{inner}'


SECTION_ICONS = {
    "Education": "fa-solid fa-graduation-cap",
    "Research Interests": "fa-solid fa-lightbulb",
    "Research Experience": "fa-solid fa-flask",
    "Paper Reproduction": "fa-solid fa-book-open",
    "Independent Study": "fa-solid fa-book-open",
    "Projects": "fa-solid fa-code-branch",
    "Team": "fa-solid fa-people-group",
    "Skills": "fa-solid fa-screwdriver-wrench",
    "Relevant Coursework": "fa-solid fa-list-check",
    "Publications and Preprints": "fa-solid fa-file-lines",
    "Article Publications": "fa-solid fa-newspaper",
    "Honors and Awards": "fa-solid fa-trophy",
    "Certificates": "fa-solid fa-award",
    "Leadership and Service": "fa-solid fa-people-group",
    "Languages": "fa-solid fa-language",
}

# The website theme only formats sections it knows ("Skills", "Certificates"), so the
# data keeps those names. The PDF can show the names used for research applications.
DISPLAY_TITLES = {"Skills": "Technical Skills", "Certificates": "Certifications"}

# Text that marks an unfinished line. Such lines show on the website but not in the PDF.
PLACEHOLDER = re.compile(r"to be (added|confirmed)", re.I)


def is_placeholder(text):
    return bool(PLACEHOLDER.search(str(text or "")))


def real_highlights(items):
    return [h for h in (items or []) if h and not is_placeholder(h)]


def render_section(title, items):
    """Return the HTML body of one section, or "" if nothing real is left to show."""
    body = ""
    if title == "Languages" and any(is_placeholder(i.get("summary")) for i in items):
        return ""  # a half-filled language list would look like a missing language
    for it in items:
        if "institution" in it:
            sub = ", ".join(x for x in [it.get("studyType"), it.get("area")] if x)
            body += entry_title(e(it["institution"]), e(span(it.get("start_date"), it.get("end_date"))))
            body += f'<p class="sub">{e(sub)}</p>' + bullets(real_highlights(it.get("highlights")))
        elif "issuer" in it:
            body += entry_title(e(it["name"]), e(fmt_date(it.get("date")))) + f'<p class="sub">{e(it.get("issuer", ""))}</p>'
        elif "awarder" in it:
            body += entry_title(e(it["title"]), e(fmt_date(it.get("date")))) + f'<p class="sub">{e(it.get("awarder", ""))}</p>'
        elif "keywords" in it:
            body += f"<li><b>{e(it['name'])}:</b> {e(it['keywords'])}</li>"
        elif "name" in it and "summary" in it and title == "Languages":
            body += f"<li><b>{e(it['name'])}:</b> {e(it['summary'])}</li>"
        elif "name" in it:  # projects
            url = it.get("url")
            right = f'<a href="{e(url)}">{e(url.replace("https://", ""))}</a>' if url else e(span(it.get("start_date"), it.get("end_date")))
            body += entry_title(e(it["name"]), right)
            body += f'<p class="sub">{e(it.get("summary", ""))}</p>' + bullets(real_highlights(it.get("highlights")))
        elif "label" in it:
            if is_placeholder(it.get("details")):
                continue
            body += f"<p class='sub'><b>{e(it['label'])}:</b> {e(it.get('details', ''))}</p>"
        elif "bullet" in it:
            if is_placeholder(it["bullet"]):
                continue
            body += f"<li>{e(it['bullet'])}</li>"
    if body and ("<li><b>" in body or body.startswith("<li>")) and "entry-title" not in body:
        body = f"<ul>{body}</ul>"
    return body


def build_html(cv):
    s = cv["sections"]
    links = {"GitHub": "https://github.com/", "LinkedIn": "https://www.linkedin.com/in/", "X": "https://x.com/"}
    icons = {"GitHub": "fa-brands fa-github", "LinkedIn": "fa-brands fa-linkedin", "X": "fa-brands fa-x-twitter"}
    contact = [
        f'<span><i class="fa-solid fa-envelope"></i> <a href="mailto:{e(cv["email"])}">{e(cv["email"])}</a></span>',
        f'<span><i class="fa-solid fa-globe"></i> <a href="{SITE}">pizzafeastbuddies.github.io/williamleong.github.io</a></span>',
    ]
    for n in cv.get("social_networks", []):
        if n["network"] in ("GitHub", "LinkedIn"):
            contact.append(
                f'<span><i class="{icons[n["network"]]}"></i> '
                f'<a href="{links[n["network"]]}{e(n["username"])}">{e(n["username"])}</a></span>'
            )
    contact.append(f'<span><i class="fa-solid fa-location-dot"></i> {e(cv["location"])}</span>')

    avatar = (ROOT / "assets/img/prof_pic.jpg").as_uri()
    out = [
        '<header><div class="head-text">',
        f"<h1>{e(cv['name'])}</h1>",
        f'<div class="label">{e(cv["label"])}</div>',
        f'<blockquote>{"".join(contact)}</blockquote>',
        f'<p class="summary">{e(cv["summary"])}</p>',
        f'</div><img alt="avatar" src="{avatar}"></header>',
    ]

    # Sections are written in the order they appear in _data/cv.yml.
    for title, items in s.items():
        body = render_section(title, items or [])
        if body or not items:
            shown = DISPLAY_TITLES.get(title, title)
            out.append(section(SECTION_ICONS.get(title, "fa-solid fa-circle"), shown, body))

    css = """
@page {
  size: A4; margin: 14mm 15mm 16mm;
  @bottom-center { content: "DO NOT SHARE MY INFORMATION WITHOUT MY PERMISSION"; color: #a0a8a6; font-size: 7.5pt; letter-spacing: .08em; font-family: Arial, sans-serif; }
}
* { box-sizing: border-box; }
body { font-family: 'Segoe UI', 'Helvetica Neue', Arial, 'Liberation Sans', 'DejaVu Sans', sans-serif; color: #2f3a3a; font-size: 10pt; line-height: 1.45; margin: 0; }
a { color: #3f7d6f; text-decoration: none; }
header { display: flex; justify-content: space-between; align-items: flex-start; gap: 18px; }
header img { width: 92px; height: 112px; object-fit: cover; object-position: center 25%; border-radius: 8px; border: 1px solid #d7e5e0; }
h1 { margin: 0; font-size: 24pt; letter-spacing: .3px; }
.label { color: #4c8c7d; font-weight: 600; margin: 2px 0 6px; }
blockquote { margin: 0; padding: 4px 0 4px 10px; border-left: 3px solid #4c8c7d; color: #5d6b68; font-size: 9pt; display: flex; flex-wrap: wrap; gap: 2px 14px; }
blockquote i { color: #4c8c7d; width: 12px; text-align: center; }
.summary { margin: 8px 0 0; }
h2 { font-size: 12.5pt; color: #4c8c7d; border-bottom: 1.5px solid #cfe0da; padding-bottom: 2px; margin: 13px 0 6px; }
h2 i { width: 18px; }
.entry-title { display: flex; justify-content: space-between; align-items: baseline; margin-top: 6px; page-break-after: avoid; }
.entry-title h3 { margin: 0; font-size: 10.5pt; }
.entry-title p { margin: 0 0 0 12px; color: #7a8784; font-size: 9pt; white-space: nowrap; }
.sub { margin: 1px 0 2px; }
ul { margin: 2px 0 4px 18px; padding: 0; }
li { margin: 1px 0; }
"""
    fa = '<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/@fortawesome/fontawesome-free@7.2.0/css/all.min.css">'
    return (
        f"<!doctype html><html lang='en'><head><meta charset='utf-8'><title>{e(cv['name'])} CV</title>"
        f"{fa}<style>{css}</style></head><body>{''.join(out)}</body></html>"
    )


def find_browser():
    for p in [
        os.path.expandvars(r"%ProgramFiles(x86)%\Microsoft\Edge\Application\msedge.exe"),
        os.path.expandvars(r"%ProgramFiles%\Microsoft\Edge\Application\msedge.exe"),
        os.path.expandvars(r"%ProgramFiles%\Google\Chrome\Application\chrome.exe"),
    ]:
        if os.path.exists(p):
            return p
    return shutil.which("chromium") or shutil.which("google-chrome") or shutil.which("chrome")


def main():
    cv = yaml.safe_load((ROOT / "_data/cv.yml").read_text(encoding="utf-8"))["cv"]
    html_path = ROOT / "_tools/cv.html"
    html_path.write_text(build_html(cv), encoding="utf-8")
    print("wrote", html_path)
    if "--html" in sys.argv:
        return
    browser = find_browser()
    if not browser:
        sys.exit("No Edge/Chrome found; open _tools/cv.html and print to PDF by hand.")
    pdf = ROOT / "assets/pdf/William_Leong_CV.pdf"
    with tempfile.TemporaryDirectory() as prof:
        subprocess.run(
            [browser, "--headless=new", "--disable-gpu", "--no-pdf-header-footer", f"--user-data-dir={prof}"]
            + (["--no-sandbox"] if sys.platform.startswith("linux") else [])
            + ["--virtual-time-budget=5000", f"--print-to-pdf={pdf}", html_path.as_uri()],
            check=True, capture_output=True,
        )
    print("wrote", pdf)


if __name__ == "__main__":
    main()
