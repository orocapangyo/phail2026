"""Recalculate the quantitative tables from the shareable study data, offline."""

import csv
import json
import math
import xml.etree.ElementTree as ET
import zipfile
from baseline import recompute
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TABLES = ROOT / "tables"
SUMMARY = json.loads((TABLES / "summary.json").read_bytes())
PAGES = json.loads((ROOT / "source/manuscript_en.json").read_bytes())
TABLE = {
    int(e[1].split(".")[0].split()[-1]): e[4]
    for p in PAGES
    for e in p["body"]
    if e[0] == "table"
}


def read(name):
    with (TABLES / (name + ".csv")).open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def check(condition, label):
    if not condition:
        raise ValueError(label)


def total(rows, column):
    return math.fsum(float(r[column]) for r in rows)


def numeric_row(number, row, values, digits=4):
    cells = TABLE[number][row][1:]
    actual = [
        float(c.replace("−", "-").replace(",", "").strip("%"))
        for cell in cells
        for c in cell.split(" / ")
    ]
    expected = [round(float(v), digits) for v in values]
    check(actual == expected, f"Table {number}, row {row + 1} {actual} != {expected}")


def scores():
    tasks = read("tasks")
    suites = ["molmo.stage_2", "molmo.lab_v5", "robolab.stage_2", "robolab.lab_v5"]
    check(
        len(tasks) == len({(r["suite"], r["position"]) for r in tasks}) == 210,
        "Duplicate task",
    )
    check(
        Counter(r["suite"] for r in tasks) == dict(zip(suites, [50, 55, 50, 55])),
        "Number in each split",
    )
    for r in tasks:
        check(
            float(r["N25H"]) - float(r["N13T"]) == float(r["delta"]), "Per-task change"
        )
        check(
            int(r["exposed"]) == max(int(r["extension"]), int(r["M2"])), "Library union"
        )
    for key, val in SUMMARY["scores_pct"].items():
        check(math.isclose(total(tasks, key) / 2.1, val), key)
    changed = [r for r in tasks if r["plan"] != "retained"]
    keep = [r for r in tasks if r["plan"] == "retained"]
    check(
        (len(changed), len(keep), total(changed, "delta")) == (28, 182, 17),
        "Targeted group",
    )
    check(
        sum(float(r["N13T"]) == 0 for r in changed) == 22,
        "Target tasks starting from zero",
    )
    check(round(total(keep, "delta"), 4) == -7.0417, "Net loss on retained tasks")
    check(
        sum(r["choice_changed_B"] == "1" for r in keep) == 8, "Observation sensitivity"
    )
    check(
        sum(r["N13T"] == "1.0" and float(r["N25H"]) < 1 for r in tasks) == 9,
        "Full-credit regressions",
    )
    for index, subset in enumerate(
        [[r for r in tasks if r["exposed"] == bit] for bit in ("1", "0")] + [tasks]
    ):
        numeric_row(
            2,
            index,
            [len(subset)] + [total(subset, c) for c in ("N13T", "N25H", "delta")],
        )
    groups = {r["group"]: r for r in read("groups")}
    for index, key in enumerate(suites + ["overall"]):
        subset = [r for r in tasks if key == "overall" or r["suite"] == key]
        d = [float(r["delta"]) for r in subset]
        values = [
            len(d),
            total(subset, "N13T"),
            total(subset, "N25H"),
            math.fsum(d),
            sum(x > 0 for x in d),
            d.count(0),
            sum(x < 0 for x in d),
        ]
        numeric_row(3, index, values)
        check(
            [
                float(groups[key][c])
                for c in ("n", "N13T", "N25H", "delta", "gains", "ties", "drops")
            ]
            == values,
            key,
        )
    for key, subset in (("target", changed), ("retained", keep)):
        for suite in suites:
            part = [r for r in subset if r["suite"] == suite]
            if part:
                check(
                    total(part, "delta") == float(groups[key + "_" + suite]["delta"]),
                    key + " " + suite,
                )
    for index, response in enumerate(("one", "diff_hash", "same_hash", None)):
        numeric_row(
            4,
            index,
            [
                sum(
                    response is None or r["response_on_" + flag] == response
                    for r in changed
                )
                for flag in "AB"
            ],
        )
    for flag in "AB":
        check(
            Counter(r["response_on_" + flag] for r in keep)
            == {"same_hash": 99, "base": 83},
            flag,
        )
    print(
        f"210 official tasks    {total(tasks, 'N13T') / 2.1:.4f}% → {total(tasks, 'N25H') / 2.1:.4f}%  ({total(tasks, 'delta') / 2.1:+.4f} pp)"
    )
    return {r["position"]: r for r in changed if r["suite"] == "robolab.stage_2"}


def commands(changed):
    pairs = read("paired_public")
    runs = {r["idx"]: r for r in read("public_official")}
    check(
        len(pairs) == len(changed) == len(runs) == 16
        and {r["idx"] for r in pairs} == set(changed) == set(runs),
        "16 public layouts",
    )
    for r in pairs:
        i = r["idx"]
        check(
            r["official_old"] == changed[i]["N13T"]
            and r["official_new"] == changed[i]["N25H"] == runs[i]["official"],
            i,
        )
        check(
            r["n_B"] == runs[i]["n_A"] and r["first"] == changed[i]["response_on_B"], i
        )
        for q in (r, runs[i]):
            check(int(q["prefix"]) == min(int(q["value_only"]), int(q["time_only"])), i)
    equal = [r for r in pairs if r["first"] == "same_hash"]
    check(
        len(equal) == 5
        and sum(r["prefix"] == r["n_A"] == r["n_B"] for r in equal) == 1,
        "Subsequent commands",
    )
    for index, r in enumerate(equal):
        numeric_row(
            5,
            index,
            [r[k] for k in ("first_len", "prefix", "through_s", "n_A", "n_B")],
            2,
        )
    for index, kind in enumerate(("public", "official")):
        a, b = (total(pairs, kind + "_" + when) for when in ("old", "new"))
        numeric_row(6, index, [a, b, b - a])
    traces = read("pose_traces")
    for i, num, samples in (("3", 727, 769), ("36", 453, 475)):
        case = [r for r in traces if r["idx"] == i]
        check(len(case) == samples and int(runs[i]["prefix"]) == num, i)
        check(math.isclose(float(case[-1]["seconds"]), float(runs[i]["through_s"])), i)
        if i == "3":
            check(
                [
                    round(max(float(r[k]) for r in case), 2)
                    for k in ("public_z_cm", "official_z_cm")
                ]
                == [20.57, 3.04],
                "Peak bottle height relative to start",
            )
        else:
            check(
                round(
                    min(
                        float(r["seconds"])
                        for r in case
                        if float(r["separation_mm"]) > 10
                    ),
                    2,
                )
                == 17.73,
                "Can displacement",
            )
    print("16 public layouts    Command and time comparisons, 1,244 object samples")


def sensitivity():
    joint = read("decisions")
    counts = Counter()
    levels = Counter()
    extra = Counter()
    for r in joint:
        n = int(r["count"])
        k = r["offset"].replace("-", "")
        levels[r["source"], r["offset"]] += n
        if k == "4" and (r["wide"] == "retain") != (r["N25H"] == "retain"):
            extra[r["role"], r["wide"]] += n
        for model in ("N25H", "no_bias", "wide"):
            for src in ("all", r["source"]):
                for role in ("any", r["role"]):
                    counts[k, model, role, src, r[model]] += n
    check(
        len(levels) == 40 and set(levels.values()) == {210},
        "420 observations × 20 conditions",
    )
    check(extra == {("common", "retain"): 226}, "Additional retained selections at ±4")
    data = {}
    for r in read("sensitivity"):
        key = tuple(r[f] for f in ("level", "variant", "role", "source"))
        same, swap, back, base, new = [
            counts[(*key, g)] for g in ("retain", "switch", "back", "base", "new")
        ]
        n = same + swap + back
        check(
            [
                int(r[k])
                for k in (
                    "n",
                    "stable",
                    "other_aux",
                    "back_to_base",
                    "base_n",
                    "new_aux",
                )
            ]
            == [n, same, swap, back, base + new, new],
            key,
        )
        check(math.isclose(float(r["pct"]), 100 * same / n), key)
        if key[3] == "all":
            data[key[:3]] = r
    check(len(data) == 165, "Offset results")
    for k, stats in SUMMARY["stress"].items():
        for model, value in stats.items():
            check(int(data[k, model, "any"]["stable"]) == value, (k, model))
    for j, k in enumerate(["1", "2", "3", "4", "6", "8", "12"]):
        r = data[k, "N25H", "any"]
        numeric_row(
            7, j, [r[f] for f in ("stable", "other_aux", "back_to_base", "pct")], 1
        )
    for j, model in enumerate(("no_bias", "N25H", "wide")):
        numeric_row(8, j, [data[k, model, "any"]["stable"] for k in "23468"])
    for j, role in enumerate(("common", "lab", "standard", "parent", "any")):
        r = data["4", "N25H", role]
        numeric_row(9, j, [r["n"], r["stable"], data["4", "wide", role]["stable"]])
    print("8,400 replay settings    retention at RGB ±4 236/508 → 462/508")


def documents():
    refs = json.loads((ROOT / "source/references.json").read_bytes())
    urls = {r["url"] for r in refs}
    ack = "The robot evaluations in this work ran on the Positronic Robotics platform (https://positronic.ro)."
    check(
        len(urls) == 20 and len(TABLE) == 9 and len(PAGES) == 12, "Manuscript structure"
    )
    for name in ("related_work_ko.md", "references.bib"):
        check(
            all(url in (ROOT / name).read_text(encoding="utf8") for url in urls), name
        )
    for lang in ("en", "ko"):
        path = "manuscript_en.json" if lang == "en" else "manuscript.json"
        pages = json.loads((ROOT / "source" / path).read_bytes())
        tables = [e for page in pages for e in page["body"] if e[0] == "table"]
        check(len(tables) == 9 and len(pages) == 12, "Number of tables and pages")
        for i, record in enumerate(tables[1:], 2):
            check(
                [r[1:] for r in record[4]] == [r[1:] for r in TABLE[i]],
                f"Table {i}, {lang}",
            )
        for ext in ("md", "typ"):
            name = f"N25H_paper_{lang}.{ext}"
            body = (ROOT / name).read_text(encoding="utf-8")
            check(all(url in body for url in urls) and ack in body, name)
        with zipfile.ZipFile(ROOT / f"N25H_paper_{lang}.docx") as z:
            check(z.testzip() is None, "DOCX integrity")
            doc = ET.fromstring(z.read("word/document.xml"))
            links = ET.fromstring(z.read("word/_rels/document.xml.rels"))
            check(
                {e.attrib["Target"] for e in links if e.get("TargetMode") == "External"}
                == urls,
                "Word links",
            )
            grids = doc.findall(".//{*}tbl")
            check(
                len(grids) == 9 and len(doc.findall(".//{*}drawing")) == 4,
                "Word tables and figures",
            )
            check(ack in "".join(doc.itertext()), "Word acknowledgements")
            for i, (table, expected) in enumerate(zip(grids, tables), 1):
                extracted = [
                    [
                        "".join(x.text or "" for x in c.findall(".//{*}t"))
                        for c in row.findall("{*}tc")
                    ]
                    for row in table.findall("{*}tr")
                ]
                check(
                    extracted == [expected[3], *expected[4]], f"{lang} DOCX, table {i}"
                )
        check(
            (ROOT / f"N25H_paper_{lang}.pdf").read_bytes().startswith(b"%PDF-"),
            "PDF header",
        )
    print(
        "English and Korean editions    9 tables, 4 Word figures, 20 cited sources, platform credit"
    )


if __name__ == "__main__":
    commands(scores())
    sensitivity()
    check(
        recompute() == (TABLES / "baseline.csv").read_text(encoding="utf-8"),
        "Baseline composition",
    )
    documents()
