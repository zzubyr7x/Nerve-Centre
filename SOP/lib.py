"""Tiny document builder for the Save7 OS SOP.

Every chapter is a Chapter object that collects HTML fragments through helper
methods, so the look stays consistent and the content files stay readable.
Content strings are HTML fragments (use <b>, <i>); keep text British.
"""

ACCENTS = ["teal", "pink"]


def _ul(items, cls=""):
    return f'<ul class="{cls}">' + "".join(f"<li>{i}</li>" for i in items) + "</ul>"


class Chapter:
    def __init__(self, key, num, title, tagline, card=None, label=None, accent=None, kind="chapter"):
        self.key = key
        self.num = num
        self.title = title
        self.tagline = tagline
        self.card = card or []
        self.kind = kind
        self.label = label if label is not None else (f"Chapter {num}" if kind == "chapter" else "")
        n = int(num) if str(num).isdigit() else 0
        self.accent = accent or ACCENTS[n % 2]
        self.parts = []
        self.procs = []  # (code, title)
        self._n = 0

    def h2(self, title, sub=None):
        s = f'<h2><span class="dot"></span>{title}</h2>'
        if sub:
            s += f'<p class="sub">{sub}</p>'
        self.parts.append(s)
        return self

    def h3(self, title):
        self.parts.append(f"<h3>{title}</h3>")
        return self

    def p(self, text, cls=""):
        self.parts.append(f'<p class="{cls}">{text}</p>')
        return self

    def ul(self, items, cls=""):
        self.parts.append(_ul(items, cls))
        return self

    def raw(self, html):
        self.parts.append(html)
        return self

    def box(self, kind, title, body):
        """kind: note (teal) | watch (amber) | cannot (pink) | rule (navy)"""
        if isinstance(body, (list, tuple)):
            body = _ul(body)
        self.parts.append(
            f'<div class="box {kind}"><div class="box-t">{title}</div><div class="box-b">{body}</div></div>'
        )
        return self

    def routine(self, items, title="Your routine"):
        self.parts.append(
            f'<div class="box routine"><div class="box-t">{title}</div>'
            + '<ol class="checks">' + "".join(f"<li>{i}</li>" for i in items) + "</ol></div>"
        )
        return self

    def proc(self, title, steps, when=None, result=None, notes=None, who=None):
        self._n += 1
        code = f"{self.num}.{self._n}"
        self.procs.append((code, title))
        pill = "pink" if self.accent == "pink" else ""
        h = '<div class="proc">'
        h += f'<div class="proc-h"><span class="num {pill}">Procedure {code}</span><span class="proc-t">{title}</span></div>'
        if who or when:
            bits = []
            if who:
                bits.append(f'<span class="k">Who</span>{who}')
            if when:
                bits.append(f'<span class="k">When</span>{when}')
            h += '<div class="proc-when">' + "".join(f"<div>{b}</div>" for b in bits) + "</div>"
        h += '<ol class="steps">' + "".join(f"<li>{s}</li>" for s in steps) + "</ol>"
        if result:
            h += f'<div class="proc-res"><b>Result.</b> {result}</div>'
        if notes:
            h += '<div class="proc-notes">' + (_ul(notes) if isinstance(notes, (list, tuple)) else notes) + "</div>"
        h += "</div>"
        self.parts.append(h)
        return self

    def table(self, head, rows, cls="", widths=None):
        t = f'<table class="tbl {cls}">'
        if widths:
            t += "<colgroup>" + "".join(f'<col style="width:{w}">' for w in widths) + "</colgroup>"
        t += "<thead><tr>" + "".join(f"<th>{h}</th>" for h in head) + "</tr></thead><tbody>"
        for r in rows:
            t += "<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>"
        t += "</tbody></table>"
        self.parts.append(t)
        return self

    def flow(self, steps, caption=None):
        """steps: list of (title, sub) tuples or strings; chips joined by chevrons."""
        h = '<div class="flow">'
        for i, s in enumerate(steps):
            title, sub = (s, "") if isinstance(s, str) else s
            col = "teal" if i % 2 == 0 else "pink"
            h += f'<div class="fnode {col}"><b>{title}</b>' + (f"<span>{sub}</span>" if sub else "") + "</div>"
            if i < len(steps) - 1:
                h += ('<div class="farrow"><svg viewBox="0 0 12 12"><path d="M3 1.5 8.5 6 3 10.5" fill="none" '
                      'stroke="#0C173B" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></svg></div>')
        h += "</div>"
        if caption:
            h += f'<p class="cap">{caption}</p>'
        self.parts.append(h)
        return self

    def render(self):
        pk = " pinkish" if self.accent == "pink" else ""
        h = f'<section class="chapter{pk}" id="{self.key}">'
        h += f'<div class="hero {self.accent}"><div class="hero-art"><i class="c1"></i><i class="c2"></i></div>'
        if self.label:
            h += f'<div class="hero-label">{self.label}</div>'
        h += f'<h1>{self.title}<span class="pd">.</span></h1>'
        h += f'<p class="hero-tag">{self.tagline}</p></div>'
        if self.card:
            h += '<div class="seatcard">'
            for k, v in self.card:
                h += f'<div class="sc"><div class="sc-k">{k}</div><div class="sc-v">{v}</div></div>'
            h += "</div>"
        h += "".join(self.parts)
        h += "</section>"
        return h


YES = '<span class="m yes"></span>'
PART = '<span class="m part"></span>'
NO = '<span class="m no"></span>'


def path(*parts):
    return '<span class="path">' + ' <i>&rsaquo;</i> '.join(parts) + "</span>"


def chip(t, kind=""):
    return f'<span class="chip {kind}">{t}</span>'
