"""Build a typeset PDF with live citation links and vector figures."""

import json
import re

import typst
from edition import EN, P, doc, figdir, pages, refs


def q(s):
    return json.dumps(s, ensure_ascii=False)


def inline(s):
    parts = []
    for j, part in enumerate(re.split(r"(\[\d+(?:–\d+)?\])", s)):
        if j % 2:
            n = int(part[1:-1].split("–")[0])
            parts.append(
                "#link("
                + q(refs[n - 1]["url"])
                + ')[#text(fill:accent,weight:"bold",size:0.87em,'
                + q(part)
                + ")]"
            )
        elif part:
            parts.append("#text(" + q(part) + ")")
    return "".join(parts)


style = r"""#let sans = ("Noto Sans CJK KR","Libertinus Serif","DejaVu Sans")
#let serif = ("Noto Serif CJK KR","Libertinus Serif","DejaVu Serif")
#let ink = rgb("#142f43")
#let main = rgb("#172831")
#let muted = rgb("#435a6b")
#let accent = rgb("#056a69")
#let rule = rgb("#c9d8dc")
#let hair = 0.5pt+rule
#set document(title: "시연 기반 로봇 조작에서 제어기 선택의 안정성과 과제 성과",author:"OPG",keywords:("robot manipulation", "demonstration", "N25H"))
#set text(font:serif,lang:"ko",size:10.4pt,fill:main)
#set par(justify:true,leading:0.69em,spacing:0.88em,linebreaks:"optimized")
#set page(paper:"a4",margin:(x:23.5mm,top:25.5mm,bottom:24mm),
 header-ascent:6mm,footer-descent:5.5mm,
 header:context [
   #set text(font:sans,size:8pt,fill:muted)
   #text(weight:"bold",fill:accent,tracking:0.7pt)[OPG] #h(4pt) #text[로봇 조작 연구] #h(1fr) #text[Physical AI Competition 2026   /   Stage 2]
   #v(3.2pt)
   #line(length:100%,stroke:0.7pt+ink)
 ],
 footer:context [
   #set text(font:sans,size:8pt,fill:muted)
   #line(length:100%,stroke:hair)
   #v(3pt)
   #text("연구 논문 초안    ·    2026. 12. 15.") #h(1fr) #text(fill:ink,weight:"bold")[N25H] #h(11pt) #counter(page).display("1 / 1",both:true)
 ])
#let headline(body)=block(above:18pt,below:12pt)[#set text(font:sans,size:17pt,weight:"bold",fill:ink)
#set par(leading:0.55em,justify:false)
#body]
#let subhead(body)=block(above:16pt,below:10pt)[#set text(font:sans,size:12.3pt,weight:"bold",fill:accent)
#set par(justify:false)
#body]
#let foottext(body)=block(above:8pt,below:11pt)[#set text(font:sans,size:9.05pt,fill:muted)
#set par(justify:false,leading:7.4pt)
#body]
#let tblcap(body)=block(above:14pt,below:7.5pt)[#set text(font:sans,weight:"bold",size:9.5pt,fill:ink)
#set par(justify:false,leading:5pt)
#body]
#let titled(body)=block(above:0pt,below:16pt)[#set text(font:sans,weight:"bold",size:24.7pt,fill:ink,tracking:-0.2pt)
#set par(justify:false,leading:0.62em)
#body]
#let engtitle(body)=block(above:7pt,below:13pt)[#set text(font:("Libertinus Serif","Noto Serif CJK KR"),size:15.4pt,fill:accent,weight:"bold",lang:"en")
#set par(justify:false,leading:5.1pt)
#body]
#let byline(body)=block(above:13pt,below:19pt)[#set text(font:sans,size:9.4pt,fill:muted)
#body
#v(6pt)
#line(length:100%,stroke:0.85pt+accent)]
#let english(body)=block(above:6pt,below:6pt)[#set text(font:"Libertinus Serif",size:12pt,fill:main,lang:"en")
#set par(justify:true,leading:8pt)
#body]
#let tablex(cols,aligns,cells,emph,count,sz:9pt,inset-y:4.4pt)=block(breakable:false,above:0pt,below:13pt)[
#set text(font:sans,size:sz,fill:ink)
#set par(justify:false,leading:5.7pt)
#table(columns:cols,align:aligns,
 inset:(x:5pt,y:inset-y),stroke:(x,y)=>(bottom: if y==count or y==0 {0.72pt+accent}else{0.4pt+rule},top:if y==0{0.95pt+ink}else{none}),
 fill:(x,y)=>if y==0{rgb("#e5eff1")}else if y==count and emph{rgb("#eff6f6")}else{white},
 ..cells)]
#let figx(path,caption)=block(breakable:false,above:14pt,below:13pt)[
#align(center,image(path,width:100%))
#foottext(caption)]
#let refentry(n,url,authors,title,detail)=block(above:0pt,below:6.1pt)[
#set text(font:("Libertinus Serif", "Noto Serif CJK KR","DejaVu Serif"),lang:"en",size:10.85pt)
#set par(leading:5.4pt,justify:false)
#grid(columns:(24pt,1fr),[ #text(font:sans,weight:"bold",fill:accent,size:8.9pt)[#n] ],[
#text(weight:"bold",fill:ink,authors) #link(url)[#text(fill:accent,title)] #text(fill:muted,detail)])]
"""


if EN:
    style = (
        style.replace(
            '"Noto Sans CJK KR","Libertinus Serif","DejaVu Sans"',
            '"Liberation Sans","Noto Sans CJK KR","DejaVu Sans"',
        )
        .replace(
            '"Noto Serif CJK KR","Libertinus Serif","DejaVu Serif"',
            '"Libertinus Serif","Noto Serif CJK KR","DejaVu Serif"',
        )
        .replace('lang:"ko"', 'lang:"en"')
        .replace(
            "시연 기반 로봇 조작에서 제어기 선택의 안정성과 과제 성과",
            pages[0]["body"][0][1].replace("\n", " "),
        )
        .replace("로봇 조작 연구", "Robot manipulation")
        .replace(
            "연구 논문 초안    ·    2026. 12. 15.",
            "Research draft    ·    15 December 2026",
        )
        .replace("24.7pt", "23.6pt")
        .replace("size:17pt", "size:16pt")
    )


def table(a):
    cap, widths, heads, rows, align = a[:5]
    assert abs(sum(widths) - 1) < 0.001 and len(heads) == len(widths)
    bold = bool(a[5]) if len(a) > 5 else False
    cols = ",".join(f"{100 * v:.6g}%" for v in widths)
    positions = ",".join(
        {"l": "left", "c": "center", "r": "right"}[x] + "+horizon" for x in align
    )
    values = []
    for j, row in enumerate([heads] + rows):
        assert len(row) == len(heads)
        for cell in row:
            ix = inline(cell)
            values.append(
                "[#strong[" + ix + "]]"
                if j == 0 or (bold and j == len(rows))
                else "[" + ix + "]"
            )
    opts = (
        "sz:9.05pt,inset-y:6pt"
        if cap.startswith(("표 1.", "Table 1."))
        else "sz:9.35pt,inset-y:6.0pt"
    )
    return (
        "#tblcap["
        + inline(cap)
        + "]\n#tablex(("
        + cols
        + "),("
        + positions
        + "),(\n"
        + ",\n".join(values)
        + "\n),"
        + str(bold).lower()
        + ","
        + str(len(rows))
        + ","
        + opts
        + ")"
    )


def refblock():
    lines = []
    for r in refs:
        yr = r["year"]
        auth = r["short"] + " (" + str(yr) + ")."
        title = r["title"] + ("" if r["title"].endswith("?") else ".")
        label = r["venue"] + "."
        lines.append(
            "#refentry("
            + ",".join(q(s) for s in (f"[{r['id']}]", r["url"], auth, title, label))
            + ")"
        )
    return "\n".join(lines)


def render():
    bodies = []
    rules = {
        "h1": "headline",
        "h2": "subhead",
        "title": "titled",
        "entitle": "engtitle",
        "byline": "byline",
        "keys": "foottext",
        "note": "foottext",
        "en": "english",
    }
    for i, page in enumerate(pages, 1):
        nodes = []
        for kind, *v in page["body"]:
            t = v[0]
            if kind in rules:
                val = (
                    inline(t)
                    if kind != "title"
                    else " #linebreak() ".join(inline(p) for p in t.split("\n"))
                )
                if kind == "entitle":
                    val = " #linebreak() ".join(
                        inline(x)
                        for x in t.replace(
                            " in Demonstration-", "\nin Demonstration-"
                        ).split("\n")
                    )
                nodes.append("#" + rules[kind] + "[" + val + "]")
            elif kind == "par":
                nodes.append(inline(t))
            elif kind == "fig":
                nodes.append(
                    "#figx(" + q(figdir + "/" + t + ".svg") + ",[" + inline(v[1]) + "])"
                )
            elif kind == "math":
                eq = (
                    r"J(j) = Q_j + 0.025 G_j + 0.001 V_j + 0.007 abs(j - c)"
                    if v[1] == "1"
                    else r'u_k = overline(u)_k + exp(-0.29 k) dot "clip"(K "sign"(e) [abs(e) - 0.006]_+, -0.009, 0.009)'
                )
                nodes.append(
                    "#block(above:11pt,below:11pt)[#grid(columns:(1fr,28pt),align:(center+horizon,right+horizon),[ $"
                    + eq
                    + "$ ],[("
                    + v[1]
                    + ")])]"
                )
            elif kind == "table":
                nodes.append(table(v))
            elif kind == "refs":
                nodes.append(refblock())
            else:
                raise ValueError(kind)
        point, ld, space = {
            1: (10.3, 0.67, 0.80),
            2: (10.4, 0.69, 0.84),
            3: (10.3, 0.67, 0.79),
            4: (10.35, 0.65, 0.79),
            5: (10.35, 0.68, 0.81),
            6: (10.3, 0.68, 0.78),
            7: (10.25, 0.63, 0.73),
            8: (10.45, 0.70, 0.8),
            9: (10.4, 0.65, 0.79),
            10: (10.35, 0.68, 0.8),
            11: (10.45, 0.72, 0.93),
        }.get(i, (10.4, 0.68, 0.82))
        point += 1.0
        ld += 0.24
        space += 0.54
        if EN:
            point, ld, space = {
                1: (12.5, 0.64, 0.86),
                3: (12.0, 0.6, 0.8),
                4: (11.9, 0.61, 0.81),
                7: (11.9, 0.61, 0.8),
            }.get(i, (12.35, 0.65, 0.91))
        bodies.append(
            "#set text(size:"
            + str(point)
            + "pt)\n#set par(leading:"
            + str(ld)
            + "em,spacing:"
            + str(space)
            + "em)\n"
            + "\n\n".join(nodes)
        )
    content = style + "\n\n" + "\n\n#pagebreak()\n\n".join(bodies) + "\n"
    (P / (doc + ".typ")).write_text(content, encoding="utf-8")
    f = typst.Compiler(str(P / (doc + ".typ")), root=str(P))
    b, w = f.compile_with_warnings()
    if w:
        for x in w[:12]:
            print(x)
    (P / (doc + ".pdf")).write_bytes(b)
    print("PDF bytes", len(b))


if __name__ == "__main__":
    render()
