"""Build the Save7 OS SOP: HTML -> PDF via headless Chrome, two passes so the
contents and procedure index carry real page numbers.

    python3 build.py
"""
import json, os, re, subprocess, sys, importlib

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
OUT_HTML = os.path.join(HERE, "Save7-OS-SOP.html")
OUT_PDF = os.path.join(HERE, "Save7-OS-SOP.pdf")

MODULES = ["c_found", "c_seats1", "c_seats2", "c_seats3"]


def load():
    chapters = []
    for m in MODULES:
        try:
            mod = importlib.import_module(m)
        except ModuleNotFoundError:
            continue
        chapters += [v for v in mod.__dict__.get("ORDER", [])] or [mod.F]
    appx = None
    try:
        appx = importlib.import_module("c_appx")
    except ModuleNotFoundError:
        pass
    return chapters, appx


def cover():
    return f'''<div class="cover">
<div class="bg1"></div><div class="bg2"></div><div class="c-teal"></div><div class="c-pink"></div>
<img class="logo" src="assets/Save7-logo-horizontal.png" alt="Save Seven">
<div class="txt">
  <p class="eyebrow">Standard Operating Procedure</p>
  <h1>Save7 OS<span class="pd">.</span><br>Seat by seat.</h1>
  <p class="sub">How to use every part of the platform: what each seat opens, owes and decides, and the steps to do it.</p>
</div>
<div class="meta"><div><b>Version 1.0 · 9 December 2026</b>Drawn from the Nerve Centre specification (CONTEXT.md, 8 Dec 2026)<br>For every Save7 volunteer and seat-holder · Internal</div>
<img class="mark" src="assets/Save7-V7-mark.png" alt=""></div>
</div>'''


def about():
    return '''<section class="front">
<h1>About this guide<span class="pd">.</span></h1>
<p class="lede">This is the operating manual for Save7 OS, Save7's internal platform at os.save7.org. It covers every
hub and feature, arranged by <b>seat</b>: each chapter is written for the people who hold that seat and covers
what they open, what they owe, what they decide and how to do each task step by step.</p>
<div class="two"><div>
<h3>How to use it</h3>
<ul>
<li><b>Everyone reads Part 1, Foundations.</b> It covers getting in, the map, the Dashboard and the ground rules.</li>
<li><b>Then read the chapter for each seat you hold.</b> The table on the next page tells you which. If you hold two seats, read both chapters: your Shell shows both together.</li>
<li>Each chapter opens with a <b>seat card</b>, works through numbered <b>procedures</b>, and ends with <b>what stays outside the seat</b> and a <b>routine</b>.</li>
<li>Appendix A is a who-can-do-what matrix, B lists who opens which hub and page, and C is the glossary.</li>
</ul>
</div><div>
<h3>Conventions</h3>
<ul>
<li><span class="path">Operations Hub <i>&rsaquo;</i> Compliance <i>&rsaquo;</i> MOUs</span> is a route through the navigation.</li>
<li><span class="num">Procedure 4.2</span> is a numbered task. Procedure numbers are listed in the index after the contents.</li>
<li>Words with capitals (Key Result, Duty, Season) have one exact meaning, given in the glossary.</li>
<li><span class="chip">Teal</span> boxes are notes, <span class="chip amber">amber</span> boxes are cautions, and <span class="chip pink">pink</span> boxes list what the seat does not do.</li>
</ul>
</div></div>
<div class="box watch"><div class="box-t">Which version this describes</div><div class="box-b">This guide describes Save7 OS's <b>target model</b> as specified by the Nerve Centre planning effort as at 8 December 2026. That includes the seats, hubs and rules Exco have settled. Save7 OS today may still differ in places while the build catches up. Parts marked <i>under construction</i> (the Tech and Education hubs, the Incident log) exist on the map but are not built yet. Where the guide and the live screen disagree, tell the Tech Department through a Feature idea.</div></div>
<div class="box note"><div class="box-t">A note on names</div><div class="box-b"><b>Save7 OS</b> is the platform: the one system you sign in to. <b>Nerve Centre</b> is the planning effort that designs its structure. It is not a separate app. This guide uses the platform's own names for every hub, page and seat, so the words here match the words on screen.</div></div>
</section>'''


SEATS = [
    ("Every member (Volunteer)", "1", "Everyone holds this layer underneath any seat."),
    ("Department member", "1, 3", "Joining in Chapter 1; working inside the hub in Chapter 3."),
    ("Project Team member", "1", "The Board, Tasks and leaving."),
    ("Project Lead · co-lead", "2", "A status from an MOU record, not a seat."),
    ("Department Head · co-head", "3", "Media, Tech, Research, Education."),
    ("Branch Manager", "4", "Also covers what Branch Management does jointly."),
    ("Operations Manager", "5", "Read Chapter 4's joint section too."),
    ("Finance Manager", "6", "Read Chapter 4's joint section and Chapter 11's hub map."),
    ("General Liaison", "7", "Read Chapter 11 for the books too."),
    ("National Exco: any seat", "8", "What all four seats share."),
    ("CEO", "8, 9", ""),
    ("COO", "8, 10", "Owner of the Operations Hub."),
    ("CFO", "8, 11", "Owner of the Finance Hub."),
    ("CGO", "8, 12", "Covers funders."),
    ("Advisory board (Advising / Observing)", "13", ""),
    ("Super Admin (incl. Tech Head)", "14", "A status, granted by Exco."),
    ("Funder", "15", "Outside the organisation; for the seats that manage funders."),
]


def finder():
    rows = "".join(f"<tr><td>{s}</td><td><b>{c}</b></td><td>{n}</td></tr>" for s, c, n in SEATS)
    return f'''<section class="front">
<h1>Find your chapter<span class="pd">.</span></h1>
<p class="lede">Find each seat or status you hold and read those chapters after Part 1. The platform combines everything
you hold into one view, so this guide works the same way: chapters build on Chapter 1 rather than repeating it.</p>
<table class="tbl"><colgroup><col style="width:38%"><col style="width:12%"><col style="width:50%"></colgroup>
<thead><tr><th>If you are or hold…</th><th>Read chapter</th><th>Notes</th></tr></thead><tbody>{rows}</tbody></table>
<div class="box rule"><div class="box-t">The two axes of the organisation</div><div class="box-b">
Every volunteer belongs to a <b>branch</b> (or to none) and may also join <b>Departments</b> and <b>Project Teams</b>. The branch's
<b>Branch Management</b> (Branch Manager, Operations Manager, Finance Manager) looks after you as a person. Department Heads and Project Leads
look after the work you do in their portfolio. The two never reach into each other. Above both sits <b>National Exco</b>
(CEO, COO, CFO, CGO). The <b>General Liaison</b> is the routing point between Exco and everyone reporting to it.</div></div>
</section>'''


def contents(chapters, appx, pages):
    def pg(key):
        return pages.get(key, "")
    lis = '<li class="part"><span class="tn"></span><span class="tt">Part 1 · Everyone</span><span class="tp"></span></li>'
    for ch in chapters:
        if ch.kind == "part":
            lis += f'<li><span class="tn">F</span><span class="tt">{ch.title}<small>Getting in · the map · the Dashboard · the ladder · ground rules</small></span><span class="tp">{pg(ch.key)}</span></li>'
            lis += '<li class="part"><span class="tn"></span><span class="tt">Part 2 · Seat by seat</span><span class="tp"></span></li>'
        else:
            lis += f'<li><span class="tn">{ch.num}</span><span class="tt">{ch.title}<small>{ch.toc_note if hasattr(ch, "toc_note") else ""}</small></span><span class="tp">{pg(ch.key)}</span></li>'
    if appx:
        lis += '<li class="part"><span class="tn"></span><span class="tt">Part 3 · Reference</span><span class="tp"></span></li>'
        for k, n, t in appx.TOC:
            lis += f'<li><span class="tn">{n}</span><span class="tt">{t}</span><span class="tp">{pg(k)}</span></li>'
    return f'<section class="front"><h1>Contents<span class="pd">.</span></h1><ul class="toc">{lis}</ul></section>'


def proc_index(chapters, pages):
    out = ""
    for ch in chapters:
        if not ch.procs:
            continue
        name = ch.title if ch.kind == "part" else f"{ch.num} · {ch.title}"
        rows = "".join(
            f'<div class="row"><span class="c">{c}</span><span class="t">{t}</span><span class="pg">{pages.get("P" + c, "")}</span></div>'
            for c, t in ch.procs)
        out += f'<div class="grp"><div class="gh">{name}</div>{rows}</div>'
    return f'<section class="front"><h1>Procedure index<span class="pd">.</span></h1><p class="lede">Every numbered procedure in the guide, by chapter.</p><div class="pidx">{out}</div></section>'


def html(chapters, appx, pages):
    body = cover() + about() + finder() + contents(chapters, appx, pages) + proc_index(chapters, pages)
    body += "".join(c.render() for c in chapters)
    if appx:
        body += appx.render()
    css = open(os.path.join(HERE, "fonts.css")).read() + open(os.path.join(HERE, "sop.css")).read()
    return f'''<!doctype html><html lang="en-GB"><head><meta charset="utf-8"><title>Save7 OS · Standard Operating Procedure</title>
<style>{css}</style></head><body><div class="blob a"></div><div class="blob b"></div>{body}</body></html>'''


def render_pdf():
    subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--no-pdf-header-footer", "--generate-pdf-document-outline",
                    "--allow-file-access-from-files", "--virtual-time-budget=8000",
                    f"--print-to-pdf={OUT_PDF}", "file://" + OUT_HTML], check=True, capture_output=True)


def page_texts():
    n = int(re.search(r"Pages:\s+(\d+)", subprocess.run(["pdfinfo", OUT_PDF], capture_output=True, text=True).stdout).group(1))
    txt = subprocess.run(["pdftotext", "-layout", OUT_PDF, "-"], capture_output=True, text=True).stdout
    pages = txt.split("\f")[:n]
    return [re.sub(r"\s+", "", p).lower() for p in pages]


def find_pages(chapters, appx, texts):
    sq = lambda t: re.sub(r"\s+", "", re.sub(r"<[^>]+>", "", t)).lower().replace("&amp;", "&")
    found = {}
    start = 5
    for ch in chapters:
        for i in range(start, len(texts)):
            if sq(ch.label + ch.title)[:28] in texts[i]:
                found[ch.key] = i + 1
                start = i
                break
        for c, t in ch.procs:
            for i in range(found.get(ch.key, 1) - 1, len(texts)):
                if sq("procedure " + c) + sq(t)[:20] in texts[i]:
                    found["P" + c] = i + 1
                    break
    if appx:
        for k, n, t in appx.TOC:
            for i in range(start, len(texts)):
                if sq("appendix " + n + t)[:25] in texts[i]:
                    found[k] = i + 1
                    break
    return found


def main():
    chapters, appx = load()
    pages = {}
    for _ in range(2):
        open(OUT_HTML, "w").write(html(chapters, appx, pages))
        render_pdf()
        texts = page_texts()
        pages = find_pages(chapters, appx, texts)
    open(OUT_HTML, "w").write(html(chapters, appx, pages))
    render_pdf()
    print(json.dumps({"pages": len(page_texts()), "found": len(pages)}))
    missing = [c for ch in chapters for c, _ in ch.procs if "P" + c not in pages] + [ch.key for ch in chapters if ch.key not in pages]
    if missing:
        print("MISSING", missing)


if __name__ == "__main__":
    main()
