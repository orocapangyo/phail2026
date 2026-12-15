"""Build the linked reading list and BibTeX database from checked metadata."""

import json
from pathlib import Path

P = Path(__file__).resolve().parent.parent
refs = json.loads((P / "source/references.json").read_text(encoding="utf-8"))


def bibtxt(r):
    kind = "article" if "journal" in r else "inproceedings" if "booktitle" in r else "misc"
    authors = r["authors"]

    def author(a):
        if a in ("Physical Intelligence", "Nebius and Positronic Robotics"):
            return "{" + a + "}"
        if a == "Norman Di Palo":
            return "Di Palo, Norman"
        if a == "Sridhar Pandian Arunachalam":
            return "Arunachalam, Sridhar Pandian"
        if "," in a:
            return a
        if " " not in a:
            return "{" + a + "}"
        given, last = a.rsplit(" ", 1)
        return last + ", " + given

    d = {
        "author": " and ".join(map(author, authors)),
        "title": "{" + r["title"].replace("π₀.₅", r"$\pi_{0.5}$") + "}",
        "year": str(r["year"]),
    }
    for k in ("booktitle", "journal", "volume", "number", "series", "pages", "doi"):
        if k in r:
            d[k] = r[k]
    if r.get("arxiv"):
        d.update(eprint=r["arxiv"], archivePrefix="arXiv")
    if r.get("rule"):
        d.update(urldate="2026-12-14", howpublished="Competition rules")
    d["url"] = r["url"]
    return (
        "@"
        + kind
        + "{"
        + r["key"]
        + ",\n"
        + ",\n".join("  " + k + " = {" + str(v) + "}" for k, v in d.items())
        + "\n}\n"
    )


def make():
    assert [r["id"] for r in refs] == list(range(1, 21)) and len({r["url"] for r in refs}) == len(
        refs
    )
    (P / "references.bib").write_text("\n".join(bibtxt(r) for r in refs), encoding="utf-8")
    body = [
        "# N25H와 관련된 논문 19편과 대회 규정",
        "",
        "시연을 찾고 재사용하는 방법은 [4], [5], [6]이 가장 가깝다. 관측 변화와 실행 결과를 나누어 평가하는 근거는 [10], [11], [12], [14]에서 찾을 수 있다. 번호는 [논문 본문](N25H_paper_ko.pdf)과 같다. [BibTeX 받기](references.bib)",
        "",
        "2026년 12월 14일에 arXiv, RSS·PMLR 논문집, 학술지와 저자 공개본을 확인했다. 주요 검색어는 “robot manipulation retrieval alignment replay”, “visual imitation nearest neighbors”, “robot policy input perturbations”와 “benchmark selection bias”였다. 시연을 고르는 시점, 궤적을 조정하는 방법, 평가에서 측정하는 값의 세 기준으로 문헌을 골랐다. 특정 주제를 중심으로 선별한 목록이며 포괄적인 체계적 문헌고찰은 아니다. 저널과 학회 논문집의 링크는 가능한 경우 DOI도 병기했다. arXiv는 확인한 판본의 식별자다.",
        "",
    ]
    for r in refs:
        i = r["id"]
        if i in (1, 7, 10, 15, 17, 20):
            label = {
                1: "시연 검색과 정렬",
                7: "보정과 명령 생성",
                10: "평가와 일반화",
                15: "실험 환경",
                17: "기본 정책의 배경",
                20: "공식 문서",
            }[i]
            body.extend(["## " + label, ""])
        doi = " · [DOI](https://doi.org/" + r["doi"] + ")" if r.get("doi") else ""
        body.extend(
            [
                f"### [{i}] [{r['title']}]({r['url']})",
                "",
                f"{r['short']} ({r['year']}) · {r['venue']}" + doi,
                "",
                r["focus"] + " " + r["diff"],
                "",
            ]
        )
    (P / "related_work_ko.md").write_text("\n".join(body), encoding="utf-8")


if __name__ == "__main__":
    make()
