"""Create a linked, editable text edition of the paper."""

import json
import re

from bibliography import P, refs


def link(t):
    def cb(m):
        first, last = m.group(1), m.group(2)
        return (
            "["
            + ", ".join(
                "[" + str(i) + "](" + refs[i - 1]["url"] + ")"
                for i in range(int(first), int(last or first) + 1)
            )
            + "]"
        )

    return re.sub(r"\[(\d+)(?:–(\d+))?\]", cb, t)


def build():
    pages = json.loads((P / "source/manuscript.json").read_text(encoding="utf-8"))
    out = []
    for pg in pages:
        for kind, *args in pg["body"]:
            v = args[0] if args else ""
            if kind == "title":
                out += ["# " + v.replace("\n", " ")]
            if kind == "entitle":
                out += ["*" + v + "*"]
            if kind == "byline":
                out += [v + "   ·   연구 논문 초안"]
            if kind in ("par", "en", "keys", "note", "intro"):
                out += [link(v)]
            if kind in ("h1", "h2"):
                out += [("## " if kind == "h1" else "### ") + v]
            if kind == "math":
                out += ["> " + v + "　(" + args[1] + ")"]
            if kind == "fig":
                out += [f"![{args[1]}](figures/{v}.png)", "", args[1]]
            if kind == "table":
                title, _widths, headers, body, align = args[:5]
                lines = [
                    headers,
                    [{"r": "---:", "l": ":---", "c": ":---:"}[a] for a in align],
                ] + body
                out += ["**" + title + "**", ""] + [
                    "| " + " | ".join(link(c.replace("\n", "<br>")) for c in row) + " |"
                    for row in lines
                ]
            if kind == "refs":
                for r in refs:
                    out += [
                        f"[{r['id']}] {r['short']} ({r['year']}). [{r['title']}]({r['url']}). *{r['venue']}*.",
                        "",
                    ]
            out += [""]
    (P / "N25H_paper_ko.md").write_text("\n".join(out).rstrip() + "\n", encoding="utf8")


if __name__ == "__main__":
    build()
