#!/usr/bin/env python3
"""Lab 11 team tool (AC-U1 page-fit aid). Renders the LAST 'MOE DECISION BRIEF' in a run transcript to HTML and PDF
with FROZEN settings (Letter, 0.6in margins, Helvetica 10pt body, 8.5pt tables) and prints page and word counts.
Settings were fixed before the 1.1.1 retest and are not tuned to make a brief fit. Usage: render_brief.py <RunID>"""
import markdown, re, subprocess, sys
from pathlib import Path
R=sys.argv[1]; raw=Path(f"runs/{R}/transcript/turn_01_1_assistant.raw_copy.txt").read_text(encoding="utf-8")
i=raw.rfind("MOE DECISION BRIEF"); i=raw.rfind("\n",0,i)+1; md=raw[i:]
words=len(re.findall(r"\S+", re.sub(r"[|*#>`-]{1,}"," ",md)))
css="body{font-family:Helvetica,Arial,sans-serif;font-size:10pt;line-height:1.25} table{border-collapse:collapse;font-size:8.5pt} td,th{border:1px solid #999;padding:2px 4px;vertical-align:top} h2{font-size:13pt} h3{font-size:11pt;margin:6px 0 3px} @page{size:Letter;margin:0.6in}"
out=Path("runs/AC-U1_page_fit"); out.mkdir(exist_ok=True)
h=out/f"{R}_brief.html"; pdf=out/f"{R}_brief.pdf"
h.write_text(f"<!doctype html><meta charset=utf-8><title>{R} brief</title><style>{css}</style>"+markdown.markdown(md,extensions=["tables"]),encoding="utf-8")
subprocess.run(["/Applications/Google Chrome.app/Contents/MacOS/Google Chrome","--headless","--disable-gpu","--no-pdf-header-footer",f"--print-to-pdf={pdf.resolve()}",f"file://{h.resolve()}"],capture_output=True)
pages=len(re.findall(rb"/Type\s*/Page[^s]",pdf.read_bytes()))
print(f"{R}: brief words≈{words}, pages={pages}")
