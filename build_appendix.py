"""
Joins the evidence files into one document, evidence-appendix.md.
Run from the folder that holds your repository files:  python build_appendix.py
Then open evidence-appendix.md and print it to PDF (or paste it into your PDF).
Missing files are listed so you can fix them.
"""
import os, re
parts = [
    ("1. Dataset record and preparation steps", "dataset-record.md"),
    ("2. Insight register", "insights.md"),
    ("3. Three claims tested", "claims-tested.md"),
    ("4. Checks of the numbers", "check.md"),
    ("5. Test log", "tests.md"),
    ("6. Privacy note", "privacy-note.md"),
    ("7. AI-use log", "AI_use_log.md"),
]
out, missing = ["# Evidence appendix\n"], []
for title, name in parts:
    if not os.path.exists(name):
        missing.append(name); continue
    text = open(name, encoding="utf-8").read().strip()
    text = re.sub(r"^(#+) ", lambda m: "#" + m.group(1) + " ", text, flags=re.M)  # demote headings
    out.append("\n---\n\n## " + title + "\n\n" + text + "\n")
open("evidence-appendix.md", "w", encoding="utf-8").write("\n".join(out))
print("Wrote evidence-appendix.md from", len(parts) - len(missing), "files.")
if missing: print("Missing:", ", ".join(missing))
