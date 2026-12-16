"""
Joins the written parts of the Final Project into one document, in the required order:
cover page, evidence appendix, analysis report, board memo, decision record, the Struggle.

Run from the folder that holds your repository files:
    python build_appendix.py        (first: builds evidence-appendix.md)
    python build_final.py

It writes final-document.md and final-document.html. Open final-document.html in a browser
and choose Print > Save as PDF. (Needs:  pip install markdown)
"""
import os, re, sys

parts = [
    ("cover-page.md", None),
    ("evidence-appendix.md", "Evidence appendix"),
    ("analysis-report.md", "Analysis report"),
    ("board-memo.md", "Board memo"),
    ("decision-record.md", "Decision record"),
    ("journal.md", "The Struggle: journal"),
    ("closing-audit.md", "The Struggle: closing audit"),
]
md_chunks, missing = [], []
for name, title in parts:
    if not os.path.exists(name):
        missing.append(name); continue
    text = open(name, encoding="utf-8").read().strip()
    if title and name in ("journal.md", "closing-audit.md"):
        text = "# " + title + "\n\n" + text      # these files have no heading of their own
    md_chunks.append(text)
full = "\n\n<div class=\"pagebreak\"></div>\n\n".join(md_chunks) + "\n"
open("final-document.md", "w", encoding="utf-8").write(full)

try:
    import markdown
except ImportError:
    print("Wrote final-document.md. For the HTML/PDF version run:  pip install markdown")
    sys.exit(0)

body = markdown.markdown(full, extensions=["tables", "fenced_code"])
css = """
body { font: 11pt/1.5 Georgia, 'Times New Roman', serif; max-width: 760px; margin: 2rem auto; padding: 0 1rem; color: #111; }
h1 { font-size: 1.6rem; margin-top: 1.5rem; } h2 { font-size: 1.25rem; } h3 { font-size: 1.05rem; }
table { border-collapse: collapse; width: 100%; font-size: 9.5pt; margin: .8rem 0; }
th, td { border: 1px solid #999; padding: 4px 6px; text-align: left; vertical-align: top; }
code { font-size: 9pt; } pre { white-space: pre-wrap; background: #f4f4f4; padding: .5rem; }
blockquote { border-left: 3px solid #999; margin-left: 0; padding-left: 1rem; color: #333; }
.pagebreak { page-break-after: always; }
@media print { body { margin: 0; max-width: none; } a { color: inherit; text-decoration: none; } }
"""
html = "<!DOCTYPE html><html lang='en'><head><meta charset='utf-8'><title>Final Project</title><style>" + css + "</style></head><body>" + body + "</body></html>"
open("final-document.html", "w", encoding="utf-8").write(html)
print("Wrote final-document.md and final-document.html")
if missing: print("Missing (add these before the final run):", ", ".join(missing))
