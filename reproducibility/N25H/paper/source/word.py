"""Editable Word edition with real tables, citations and embedded graphs."""

import re
from datetime import datetime

from docx import Document
from docx.enum.table import WD_CELL_VERTICAL_ALIGNMENT as VA
from docx.enum.table import WD_TABLE_ALIGNMENT as TA
from docx.enum.text import WD_ALIGN_PARAGRAPH as PA
from docx.enum.text import WD_TAB_ALIGNMENT as TAB
from docx.opc.constants import RELATIONSHIP_TYPE as RT
from docx.oxml import OxmlElement as el
from docx.oxml.ns import qn
from docx.shared import Mm, Pt, RGBColor
from edition import EN, P, doc, figdir, pages, refs

d = Document()
sec = d.sections[0]
sec.page_width = Mm(210)
sec.page_height = Mm(297)
sec.left_margin = sec.right_margin = Mm(23)
sec.top_margin = Mm(24)
sec.bottom_margin = Mm(23)
sec.header_distance = Mm(12.7)
sec.footer_distance = Mm(12.7)
CP = d.core_properties
CP.title = pages[0]["body"][0][1].replace("\n", " ")
CP.author = "OPG"
CP.subject = "Evaluation of manipulation policies" if EN else "로봇 조작 정책의 평가"
CP.keywords = "robotics, imitation learning, N25H"
CP.comments = ""
CP.last_modified_by = "OPG"
CP.created = CP.modified = datetime(2026, 12, 15, 11, 0)
ink = "142F43"
main = "172831"
teal = "056A69"
slate = "435A6B"
line = "C9D8DC"
sans = "Liberation Sans" if EN else "Noto Sans CJK KR"
serif = "Liberation Serif" if EN else "Noto Serif CJK KR"
eng = "Liberation Serif"


def child(node, tag, **attrs):
    x = el(tag)
    for k, v in attrs.items():
        x.set(qn("w:" + k), str(v))
    node.append(x)
    return x


def font(r, name, sz, c=main, b=False):
    r.font.name = name
    r.font.size = Pt(sz)
    r.font.bold = b
    r.font.color.rgb = RGBColor.from_string(c)
    prop = r._element.get_or_add_rPr()
    f = prop.rFonts
    f.set(qn("w:eastAsia"), name if name in (serif, sans) else serif)
    child(prop, "w:lang", val="en-US", eastAsia="ko-KR")


def para(p, size, pre=0, post=0, alignment=PA.LEFT):
    f = p.paragraph_format
    f.space_before = Pt(pre)
    f.space_after = Pt(post)
    f.line_spacing = Pt(size)
    f.alignment = alignment
    f.widow_control = True
    f.keep_together = False
    child(p._p.get_or_add_pPr(), "w:snapToGrid", val="0")
    return p


def txt(p, s, name=serif, sz=10.5, c=main, b=False, link=None):
    r = p.add_run(s)
    font(r, name, sz, c, b)
    if link:
        rel = p.part.relate_to(link, RT.HYPERLINK, is_external=True)
        z = el("w:hyperlink")
        z.set(qn("r:id"), rel)
        z.append(r._r)
        p._p.append(z)
    return r


def inline(p, s, name=serif, sz=10.5, c=main, b=False):
    for j, a in enumerate(re.split(r"(\[\d+(?:–\d+)?\])", s)):
        if not a:
            continue
        if j % 2:
            txt(
                p,
                a,
                sans,
                sz - 0.75,
                teal,
                True,
                refs[int(a[1:-1].split("–")[0]) - 1]["url"],
            )
        else:
            txt(p, a, name, sz, c, b)


def rule(p, where):
    r = child(p._p.get_or_add_pPr(), "w:pBdr")
    child(r, "w:" + where, val="single", sz="6", color=line, space="5")


def numbered(p, code):
    fld = child(p._p, "w:fldSimple")
    fld.set(qn("w:instr"), code)


for j, top in enumerate([True, False]):
    p = para((sec.header if top else sec.footer).paragraphs[0], 14)
    p.paragraph_format.tab_stops.add_tab_stop(Mm(163.5), TAB.RIGHT)
    if top:
        txt(
            p,
            "OPG   Robot manipulation" if EN else "OPG   로봇 조작 연구",
            sans,
            8,
            teal,
            True,
        )
        txt(p, "\tPhysical AI Competition 2026   /   Stage 2", sans, 8, slate)
    else:
        txt(
            p,
            "Research draft    ·    15 December 2026\tN25H     "
            if EN
            else "연구 논문 초안    ·    2026. 12. 15.\tN25H     ",
            sans,
            8,
            slate,
        )
        numbered(p, "PAGE")
        txt(p, "  /  ", sans, 8, slate)
        numbered(p, "NUMPAGES")
    rule(p, "bottom" if top else "top")


def table(v):
    cap, wd, head, rows, align = v[:5]
    total = len(v) > 5 and v[5]
    p = para(d.add_paragraph(), 15, 5, 4)
    txt(p, cap, sans, 9.5, ink, True)
    p.paragraph_format.keep_with_next = True
    t = d.add_table(rows=0, cols=len(wd))
    t.alignment = TA.CENTER
    t.autofit = False
    for col, w in zip(t.columns, wd):
        col.width = Mm(164 * w)
    props = t._tbl.tblPr
    borders = child(props, "w:tblBorders")
    for kind in ["top", "bottom", "insideH"]:
        child(
            borders,
            "w:" + kind,
            val="single",
            sz=6 if kind != "insideH" else 4,
            color=teal if kind != "insideH" else line,
        )
    m = child(props, "w:tblCellMar")
    for k, n in [("top", 65), ("bottom", 65), ("left", 76), ("right", 76)]:
        child(m, "w:" + k, w=n, type="dxa")
    for i, cells in enumerate([head] + rows):
        rr = t.add_row()
        props = rr._tr.get_or_add_trPr()
        child(props, "w:cantSplit")
        if i == 0:
            child(props, "w:tblHeader", val="1")
        emph = i == 0 or (total and i == len(rows))
        for j, (c, r) in enumerate(zip(rr.cells, cells)):
            c.width = Mm(164 * wd[j])
            c.vertical_alignment = VA.CENTER
            if emph:
                child(
                    c._tc.get_or_add_tcPr(),
                    "w:shd",
                    fill="E5EFF1" if i == 0 else "EFF6F6",
                )
            p = para(
                c.paragraphs[0],
                13.4,
                alignment={"r": PA.RIGHT, "l": PA.LEFT, "c": PA.CENTER}[align[j]],
            )
            inline(
                p,
                r,
                sans,
                8.55 if cap.startswith(("표 1.", "Table 1.")) else 8.9,
                ink,
                emph,
            )


def addrefs():
    for r in refs:
        p = para(d.add_paragraph(), 12.45, 0, 3.85)
        pf = p.paragraph_format
        pf.left_indent = Pt(22)
        pf.first_line_indent = Pt(-22)
        pf.tab_stops.add_tab_stop(Pt(22))
        pf.keep_together = True
        txt(p, f"[{r['id']}]\t", sans, 8.0, teal, True)
        txt(p, f"{r['short']} ({r['year']}). ", eng, 9.85, ink, True)
        title = r["title"] + ("" if r["title"].endswith("?") else ".")
        txt(p, title, eng, 9.85, teal, False, r["url"])
        txt(p, " " + r["venue"] + ".", eng, 9.8, slate)


for num, page in enumerate(pages, 1):
    for i, (kind, *v) in enumerate(page["body"]):
        s = v[0]
        if kind == "table":
            table(v)
            continue
        if kind == "refs":
            addrefs()
            continue
        p = d.add_paragraph()
        if kind in ["h1", "h2", "title"]:
            style, pnt, lh, clr = {
                "h1": ("Heading 1", 16.8, 26, ink),
                "h2": ("Heading 2", 12.5, 20.2, teal),
                "title": ("Title", 22.6 if EN else 23.7, 32 if EN else 34, ink),
            }[kind]
            if kind != "title":
                p.style = style
            para(p, lh, 9 if i else 0, 6 if kind != "title" else 10)
            txt(p, s, sans, pnt, clr, True)
            p.paragraph_format.keep_with_next = True
        elif kind == "entitle":
            para(p, 19, 0, 8)
            txt(
                p,
                s.replace(" in Demonstration-", "\nin Demonstration-"),
                eng,
                14.7,
                teal,
                True,
            )
        elif kind == "byline":
            para(p, 16, 2, 14)
            txt(p, s, sans, 9.0, slate)
            rule(p, "bottom")
        elif kind == "en":
            para(p, 16, 1, 6, PA.JUSTIFY)
            txt(p, s, eng, 11.3)
        elif kind in ("keys", "note"):
            para(p, 14, 5, 6)
            inline(p, s, sans, 8.8, slate)
        elif kind == "math":
            para(p, 18, 3, 8, PA.CENTER)
            txt(p, s + "      (" + v[1] + ")", eng, 11.15, ink)
        elif kind == "fig":
            pf = p.paragraph_format
            pf.space_after = Pt(1)
            pf.space_before = Pt(6)
            pf.keep_with_next = True
            pf.line_spacing = 1.0
            p.alignment = PA.CENTER
            pic = p.add_run().add_picture(str(P / figdir / (s + ".png")), width=Mm(162))
            pic._inline.docPr.set("descr", v[1])
            p = para(d.add_paragraph(), 14, 2, 8)
            txt(p, v[1], sans, 8.7, slate)
        else:
            assert kind == "par"
            para(
                p,
                16.8 if EN else 17.7,
                5 if i and page["body"][i - 1][0] == "table" else 0,
                7.1,
                PA.JUSTIFY,
            )
            inline(p, s, serif, 11.6 if EN else 10.45)
        if i == 0 and num > 1:
            p.paragraph_format.page_break_before = True
d.save(P / (doc + ".docx"))
