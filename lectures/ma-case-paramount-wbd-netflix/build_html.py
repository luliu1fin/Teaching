"""Convert the case-study markdown files into print-ready HTML."""
from pathlib import Path
import re
import markdown

BASE = Path(__file__).parent

# Documents to convert: (md filename, html filename, title, subtitle, color band)
DOCS = [
    ("00-facilitator-guide.md", "facilitator-guide.html",
     "Facilitator Guide", "M&A Live Case — The Battle for Warner Bros. Discovery",
     "#1f3a5f"),
    ("01-camp-netflix.md", "student-netflix.html",
     "NETFLIX CAMP", "Confidential briefing — M&A live case study",
     "#E50914"),
    ("02-camp-wbd.md", "student-wbd.html",
     "WARNER BROS. DISCOVERY CAMP", "Confidential briefing — M&A live case study",
     "#0A5FFF"),
    ("03-camp-paramount.md", "student-paramount.html",
     "PARAMOUNT SKYDANCE CAMP", "Confidential briefing — M&A live case study",
     "#00538F"),
    ("05-sources.md", "sources.html",
     "Master Source List", "M&A Live Case — Warner Bros. Discovery",
     "#444444"),
]

CSS = """
:root {
  --ink: #1a1a1a;
  --muted: #555;
  --rule: #e0e0e0;
  --accent: {ACCENT};
  --bg-soft: #fafafa;
}
* { box-sizing: border-box; }
html { font-size: 16px; }
body {
  font-family: "Georgia", "Cambria", "Times New Roman", serif;
  color: var(--ink);
  line-height: 1.55;
  max-width: 7.5in;
  margin: 0.6in auto 0.6in;
  padding: 0 0.25in;
  background: #fff;
  -webkit-font-smoothing: antialiased;
}
.cover {
  border-left: 6px solid var(--accent);
  padding: 0.6rem 1.1rem 0.9rem;
  margin: 0 0 1.5rem;
  background: var(--bg-soft);
}
.cover .eyebrow {
  font-family: "Helvetica Neue", "Arial", sans-serif;
  font-size: 0.78rem;
  letter-spacing: 0.14em;
  text-transform: uppercase;
  color: var(--accent);
  font-weight: 700;
  margin-bottom: 0.2rem;
}
.cover .instructor {
  font-family: "Helvetica Neue", "Arial", sans-serif;
  font-size: 0.72rem;
  letter-spacing: 0.1em;
  color: var(--muted);
  margin-bottom: 0.45rem;
}
.cover h1 {
  font-family: "Helvetica Neue", "Arial", sans-serif;
  color: var(--accent);
  font-size: 1.8rem;
  font-weight: 800;
  line-height: 1.1;
  margin: 0 0 0.3rem;
  letter-spacing: -0.01em;
}
.cover .subtitle {
  font-size: 0.95rem;
  color: var(--muted);
  font-style: italic;
  margin: 0;
}
h1, h2, h3, h4 {
  font-family: "Helvetica Neue", "Arial", sans-serif;
  color: var(--ink);
  line-height: 1.25;
}
h1 { font-size: 1.55rem; margin-top: 2rem; border-bottom: 2px solid var(--accent); padding-bottom: 0.3rem; }
h2 { font-size: 1.25rem; margin-top: 1.8rem; color: var(--accent); }
h3 { font-size: 1.05rem; margin-top: 1.3rem; }
h4 { font-size: 0.95rem; margin-top: 1rem; text-transform: uppercase; letter-spacing: 0.05em; color: var(--muted); }
p, li { font-size: 0.98rem; }
p { margin: 0.5rem 0 0.9rem; }
ul, ol { margin: 0.4rem 0 0.9rem 1.3rem; padding: 0; }
li { margin-bottom: 0.3rem; }
strong { color: #000; }
em { color: #333; }
hr {
  border: none;
  height: 1px;
  background: var(--rule);
  margin: 1.5rem 0;
}
table {
  width: 100%;
  border-collapse: collapse;
  margin: 0.8rem 0 1.2rem;
  font-size: 0.92rem;
}
th, td {
  border: 1px solid var(--rule);
  padding: 0.45rem 0.6rem;
  vertical-align: top;
  text-align: left;
}
th {
  background: var(--bg-soft);
  font-family: "Helvetica Neue", "Arial", sans-serif;
  font-weight: 600;
  font-size: 0.85rem;
  letter-spacing: 0.02em;
}
blockquote {
  border-left: 3px solid var(--accent);
  margin: 1rem 0;
  padding: 0.2rem 0 0.2rem 0.9rem;
  color: var(--muted);
  font-style: italic;
}
code {
  font-family: "Consolas", "Menlo", monospace;
  font-size: 0.88em;
  background: var(--bg-soft);
  padding: 0.08em 0.3em;
  border-radius: 3px;
}
/* Footnotes */
.footnote {
  font-size: 0.85rem;
  color: var(--muted);
}
sup a {
  color: var(--accent);
  text-decoration: none;
  font-weight: 600;
}
.footnote, .footnotes {
  margin-top: 2rem;
  padding-top: 0.8rem;
  border-top: 2px solid var(--rule);
  font-size: 5px;
  line-height: 1.15;
  color: var(--muted);
  word-break: break-word;
}
.footnote hr, .footnotes hr { display: none; }
.footnote ol, .footnotes ol { margin-left: 1.1rem; padding-left: 0.3rem; }
.footnote li, .footnotes li { margin-bottom: 0.3rem; }
.footnote p, .footnotes p { margin: 0.15rem 0; font-size: inherit; }
.footnote-ref, .footnote-backref { text-decoration: none; font-size: 0.85em; }
/* Checkbox-like bullet for voting options */
li:has(> strong:first-child) { list-style-type: none; }
/* Print */
@page {
  size: Letter;
  margin: 0.55in 0.6in;
}
@media print {
  body { margin: 0; max-width: none; padding: 0; }
  .cover { page-break-inside: avoid; }
  h1, h2, h3 { page-break-after: avoid; }
  table, blockquote { page-break-inside: avoid; }
  tr { page-break-inside: avoid; }
  a { color: inherit; text-decoration: none; }
}
.badge {
  display: inline-block;
  background: var(--accent);
  color: #fff;
  font-family: "Helvetica Neue", sans-serif;
  font-size: 0.72rem;
  font-weight: 700;
  letter-spacing: 0.12em;
  padding: 0.1rem 0.5rem;
  border-radius: 2px;
  vertical-align: middle;
}
"""

HTML_TEMPLATE = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{TITLE} — Paramount / WBD / Netflix Case</title>
<style>
{CSS}
</style>
</head>
<body>
<div class="cover">
  <div class="eyebrow">FNCE2510 &middot; The Finance of Buyouts and Acquisitions</div>
  <div class="instructor">Prof. Lu Liu &middot; Live Case Study</div>
  <h1>{TITLE}</h1>
  <p class="subtitle">{SUBTITLE}</p>
</div>
{BODY}
</body>
</html>
"""

def strip_first_h1(md_text: str) -> str:
    """Remove the document's first # heading (it's replaced by the cover)."""
    lines = md_text.splitlines()
    out = []
    removed = False
    for line in lines:
        if not removed and line.startswith("# ") and not line.startswith("## "):
            removed = True
            continue
        out.append(line)
    return "\n".join(out).lstrip()


def convert(md_path: Path, html_path: Path, title: str, subtitle: str, accent: str):
    text = md_path.read_text(encoding="utf-8")
    text = strip_first_h1(text)

    md = markdown.Markdown(
        extensions=[
            "extra",           # tables, footnotes, fenced code
            "sane_lists",
            "smarty",
            "toc",
        ],
        output_format="html5",
    )
    body = md.convert(text)

    # Replace checkbox placeholders ☐ ✓ so they render nicely (leave as UTF-8, but add class)
    body = body.replace("☐", '<span style="display:inline-block;border:1.5px solid #555;width:0.95em;height:0.95em;vertical-align:-2px;margin-right:0.35em;"></span>')

    html = HTML_TEMPLATE.format(
        TITLE=title,
        SUBTITLE=subtitle,
        CSS=CSS.replace("{ACCENT}", accent),
        BODY=body,
    )
    html_path.write_text(html, encoding="utf-8")
    print(f"wrote {html_path.name}  ({len(html):,} bytes)")


def main():
    for md_name, html_name, title, subtitle, accent in DOCS:
        convert(BASE / md_name, BASE / html_name, title, subtitle, accent)


if __name__ == "__main__":
    main()
