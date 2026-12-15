"""Vector diagrams and charts. No images of individual trials are distributed."""

import csv
import tempfile
from pathlib import Path

import matplotlib as mpl
import numpy as np

mpl.use("Agg")
import matplotlib.pyplot as plt
from fontTools.ttLib import TTFont
from matplotlib import font_manager as fm
from matplotlib.patches import FancyArrowPatch, Rectangle
from matplotlib.path import Path as MplPath

temp = tempfile.TemporaryDirectory()
root = Path(__file__).resolve().parents[1]
tab = root / "tables"
from edition import EN, figdir

dest = root / figdir
dest.mkdir(parents=True, exist_ok=True)
for style in ("Regular", "Bold"):
    p = Path("/usr/share/fonts/opentype/noto/NotoSansCJK-" + style + ".ttc")
    out = Path(temp.name) / (style + ".otf")
    f = TTFont(p, fontNumber=1)
    f.save(out)
    f.close()
    fm.fontManager.addfont(str(out))
ink = "#142F43"
muted = "#455F70"
grid = "#D4DFE3"
deep = "#075D63"
teal = "#087A78"
copper = "#B34C29"
navy = "#244C76"
pale = "#EFF6F6"
mpl.rcParams.update(
    {
        "font.family": "Liberation Sans" if EN else "Noto Sans CJK KR",
        "font.size": 9,
        "axes.spines.top": False,
        "axes.spines.right": False,
        "axes.spines.left": False,
        "axes.spines.bottom": False,
        "axes.labelcolor": muted,
        "xtick.color": muted,
        "ytick.color": muted,
        "text.color": ink,
        "axes.unicode_minus": True,
        "svg.fonttype": "path",
        "svg.hashsalt": "opg-2026",
        "lines.solid_capstyle": "round",
        "xtick.major.size": 0,
        "ytick.major.size": 0,
        "legend.frameon": False,
        "axes.axisbelow": True,
    }
)


def read(n):
    with (tab / n).open(encoding="utf-8-sig") as h:
        return list(csv.DictReader(h))


def save(fig, slug):
    fig.savefig(dest / (slug + ".png"), dpi=320, facecolor="white")
    svg = dest / (slug + ".svg")
    fig.savefig(svg, facecolor="white", metadata={"Date": None})
    # Matplotlib inserts trailing spaces in multiline vector paths.
    lines = svg.read_text(encoding="utf-8").splitlines()
    svg.write_text("\n".join(line.rstrip() for line in lines) + "\n", encoding="utf-8")
    plt.close(fig)


def architecture():
    f = plt.figure(figsize=(7.15, 2.43))
    a = f.add_axes((0, 0, 1, 1))
    a.set(xlim=(0, 715), ylim=(0, 243))
    a.axis("off")

    def block(x, y, w, h, title, sub, fc=pale, ec=deep):
        a.add_patch(Rectangle((x, y), w, h, facecolor=fc, edgecolor=ec, linewidth=0.85))
        a.text(
            x + w / 2,
            y + h * 0.68,
            title,
            ha="center",
            va="center",
            fontsize=9.8,
            weight="bold",
            color=ec,
        )
        a.text(
            x + w / 2,
            y + h * 0.297,
            sub,
            ha="center",
            va="center",
            fontsize=8.0,
            linespacing=1.42,
            color=ink,
        )

    def path(p, col=deep, dash=False):
        a.add_patch(
            FancyArrowPatch(
                path=MplPath(p),
                arrowstyle="-|>",
                mutation_scale=8,
                lw=1.2,
                color=col,
                linestyle="--" if dash else "-",
                joinstyle="round",
            )
        )

    block(
        4,
        124,
        142,
        79,
        ("Observation" if EN else "관측"),
        (
            "Instruction · 3 RGB views\n7 joints · gripper"
            if EN
            else "지시문 · RGB 영상 3개\n관절 7개 · 집게 1개"
        ),
        fc="#F5F7F9",
        ec=muted,
    )
    block(
        181,
        124,
        157,
        79,
        ("Controller selection" if EN else "초기 제어기 선택"),
        (
            "187 extensions\n61 conditional M2 skills"
            if EN
            else "확장 제어기 187개\n조건부 M2 제어기 61개"
        ),
    )
    block(
        382,
        124,
        161,
        79,
        ("Trajectory tracking" if EN else "궤적 추적"),
        (
            "Update progress\nCorrect joint targets"
            if EN
            else "진행 위치 갱신\n관절 오차 보정"
        ),
    )
    block(
        578,
        124,
        133,
        79,
        ("Action chunk" if EN else "명령 묶음"),
        ("Joint and\ngripper targets" if EN else "관절 목표값과\n집게 목표값"),
        fc="#F5F7F9",
        ec=muted,
    )
    block(
        306,
        9,
        227,
        67,
        ("Base policy" if EN else "기본 정책으로 전환"),
        ("One of three routes" if EN else "세 기본 정책 중 지정된 경로"),
        fc="#FCF4EE",
        ec=copper,
    )
    path([(146, 164), (180, 164)])
    path([(338, 164), (381, 164)])
    path([(543, 164), (577, 164)])
    path([(260, 124), (260, 42), (305, 42)], copper)
    a.text(
        244,
        51,
        ("No match" if EN else "일치 후보 없음"),
        ha="right",
        va="center",
        fontsize=8.6,
        color=copper,
    )
    path([(461, 124), (461, 77)], copper)
    a.text(
        448,
        99,
        ("Track ends" if EN else "추적 종료"),
        ha="right",
        va="center",
        fontsize=8.4,
        color=copper,
    )
    path([(533, 42), (645, 42), (645, 123)], copper)
    path([(645, 203), (645, 231), (75, 231), (75, 204)], muted, True)
    a.text(
        359,
        231,
        ("Next observation" if EN else "다음 제어 주기의 관측"),
        ha="center",
        va="center",
        color=muted,
        fontsize=8.5,
        bbox={"facecolor": "white", "pad": 2.2, "edgecolor": "none"},
    )
    save(f, "01_policy")


def scores():
    d = {r["group"]: r for r in read("groups.csv")}
    rnames = [
        "target_robolab.stage_2",
        "target_molmo.lab_v5",
        "target_robolab.lab_v5",
        "retained",
    ]
    # Cumulative point balance. Endpoints are real scores, internal steps are an accounting identity.
    names = [
        "N13T",
        ("RoboLab\n16 standard" if EN else "RoboLab\n표준 16개"),
        ("MolmoSpaces\n2 lab" if EN else "MolmoSpaces\n실험실 2개"),
        ("RoboLab\n10 lab" if EN else "RoboLab\n실험실 10개"),
        ("182 other\ntasks" if EN else "기존 선택\n182개"),
        "N25H",
    ]
    z = [float(d["overall"]["N13T"])]
    for n in rnames:
        z.append(z[-1] + float(d[n]["delta"]))
    assert abs(z[-1] - float(d["overall"]["N25H"])) < 1e-9
    f = plt.figure(figsize=(7.15, 2.50))
    a = f.add_axes((0.065, 0.215, 0.926, 0.713))
    a.set_ylim(144, 170.5)
    a.set_xlim(-0.56, 5.55)
    a.set_yticks([145, 150, 155, 160, 165, 170])
    a.grid(axis="y", color=grid, lw=0.6)
    a.set_xticks(range(6), names, fontsize=8.5)
    a.tick_params(axis="y", labelsize=8.25)
    a.text(
        -0.47,
        171.15,
        ("Cumulative raw score" if EN else "누적 원점수"),
        ha="left",
        va="bottom",
        color=muted,
        fontsize=8,
    )
    a.axhline(168, color=muted, lw=0.8, dashes=[4, 2])
    a.text(
        5.47,
        168.5,
        ("80% = 168" if EN else "80% 기준 168"),
        ha="right",
        va="bottom",
        color=muted,
        fontsize=8.1,
    )
    w = 0.58
    for i, v in enumerate(z):
        a.plot([i + w / 2, i + 1 - w / 2], [v, v], c=muted, lw=0.82)
        if i:
            b = z[i - 1]
            color = teal if v > b else copper
            a.bar(i, abs(v - b), bottom=min(b, v), width=w, color=color)
            label = f"{v - b:+.4f}".rstrip("0").rstrip(".").replace("-", "−")
            a.text(
                i,
                min(v, b) - 0.8 if v < b else max(v, b) + 0.65,
                label,
                ha="center",
                va="top" if v < b else "bottom",
                weight="bold",
                color=color,
                fontsize=9.4,
                bbox={"facecolor": "white", "edgecolor": "none", "pad": 0.32},
            )
    for i, v in ((0, z[0]), (5, z[-1])):
        a.hlines(v, i - w / 2, i + w / 2, color=navy, lw=3.7)
        a.scatter([i], [v], s=29, facecolor="white", edgecolor=navy, lw=1.7, zorder=5)
        a.text(
            i,
            v + 1.15,
            f"{v:.4f}",
            ha="center",
            va="bottom",
            weight="bold",
            color=navy,
            fontsize=9.9,
        )
    save(f, "02_points")


def poses():
    rows = read("pose_traces.csv")
    f, axes = plt.subplots(1, 2, figsize=(7.15, 2.89))
    f.subplots_adjust(left=0.063, right=0.984, top=0.757, bottom=0.199, wspace=0.184)
    for i, (k, task, ticks) in enumerate(
        [
            (3, ("Sauce bottle" if EN else "소스병 옮기기"), [0, 10, 20, 30, 40, 50]),
            (36, ("Can packing" if EN else "캔 포장하기"), [0, 5, 10, 15, 20, 25, 30]),
        ]
    ):
        a = axes[i]
        z = [row for row in rows if int(row["idx"]) == k]
        x, y, b, s = map(
            np.array,
            zip(
                *[
                    (
                        float(r["seconds"]),
                        float(r["public_z_cm"]),
                        float(r["official_z_cm"]),
                        float(r["separation_mm"]),
                    )
                    for r in z
                ]
            ),
        )
        diff = x[s > 10][0]
        a.grid(axis="y", color=grid, lw=0.62)
        a.set(
            xlim=(0, x[-1]), ylim=(-2.2, 24.5), yticks=[0, 5, 10, 15, 20], xticks=ticks
        )
        a.axhline(0, color="#9BAFB9", lw=0.8)
        a.plot(x, y, color=teal, lw=1.6, label=("Public layout" if EN else "공개 배치"))
        a.plot(
            x,
            b,
            color=copper,
            dashes=(3, 1.8),
            lw=1.45,
            label=("Official run" if EN else "공식 평가"),
        )
        a.axvline(diff, color=muted, lw=0.9, dashes=[2, 2])
        a.text(
            diff + 0.016 * x[-1],
            23.1,
            f"{diff:.2f} s" if EN else f"{diff:.2f}초",
            va="top",
            color=muted,
            ha="left",
            fontsize=8,
        )
        a.tick_params(labelsize=8.1)
        a.text(
            0,
            1.1,
            ("A" if i == 0 else "B") + "   " + task,
            ha="left",
            va="bottom",
            transform=a.transAxes,
            weight="bold",
            fontsize=10.1,
        )
        a.text(
            0.5,
            -0.32,
            ("Simulation time (s)" if EN else "시뮬레이션 시간 (초)"),
            ha="center",
            va="bottom",
            transform=a.transAxes,
            color=muted,
            fontsize=8.4,
        )
    f.text(
        0.012,
        0.961,
        ("Height above starting position (cm)" if EN else "시작점 대비 높이 (cm)"),
        ha="left",
        va="center",
        color=muted,
        fontsize=8.5,
    )
    h, l = axes[0].get_legend_handles_labels()
    f.legend(
        h,
        l,
        loc="center right",
        bbox_to_anchor=(0.992, 0.957),
        fontsize=8.5,
        ncol=2,
        columnspacing=1.55,
    )
    save(f, "03_contact")


def robustness():
    data = read("sensitivity.csv")

    def cut(name, g, k, field="pct"):
        (r,) = [
            r
            for r in data
            if r["variant"] == name
            and r["source"] == "all"
            and r["role"] == g
            and r["level"] == str(k)
        ]
        return float(r[field])

    f = plt.figure(figsize=(7.15, 3.04))
    a = f.add_axes((0.071, 0.197, 0.696, 0.586))
    a.grid(axis="y", color=grid, lw=0.7)
    x = [0, 1, 2, 3, 4, 6, 8, 12]
    a.set(xlim=(-0.3, 12.32), ylim=(-1, 105), yticks=[0, 20, 40, 60, 80, 100], xticks=x)
    a.tick_params(labelsize=8.5)
    a.axvspan(3, 4, facecolor="#F8F1EA")
    for j, (lab, n, col, mark) in enumerate(
        [
            ("wide", ("Wider range" if EN else "탐색용 보정 범위 확장"), teal, "s"),
            ("N25H", ("Submitted N25H" if EN else "제출본 N25H"), navy, "o"),
        ]
    ):
        y = [cut(lab, "any", k) for k in x]
        a.plot(
            x,
            y,
            linewidth=1.7,
            ls="--" if j == 0 else "-",
            color=col,
            label=n,
            marker=mark,
            ms=5.5 if j == 0 else 4.1,
            mfc="white" if j == 0 else col,
            mew=1.1,
        )
    for x0, y, t, col, ha in [
        (2.86, 85, "96.3%", navy, "right"),
        (4.18, 37, "46.5%", navy, "left"),
        (4.25, 95.6, "90.9%", teal, "left"),
    ]:
        a.text(
            x0,
            y,
            t,
            weight="bold",
            fontsize=8.6,
            color=col,
            ha=ha,
            va="center",
            bbox={"facecolor": "white", "alpha": 0.88, "edgecolor": "none", "pad": 0.6},
        )
    a.text(
        0.5,
        -0.28,
        ("Absolute RGB offset per channel" if EN else "RGB 채널별 가산량의 절댓값"),
        transform=a.transAxes,
        ha="center",
        va="center",
        fontsize=9,
        color=muted,
    )
    f.text(
        0.012,
        0.932,
        ("Selection retention (%)" if EN else "선택 유지율 (%)"),
        color=muted,
        fontsize=9,
    )
    h, l = a.get_legend_handles_labels()
    f.legend(
        h[::-1],
        l[::-1],
        loc="center right",
        bbox_to_anchor=(0.792, 0.948),
        ncol=2,
        fontsize=8.6,
        columnspacing=1.4,
    )
    f.add_artist(plt.Line2D([0.804, 0.804], [0.123, 0.91], lw=0.85, c=grid))
    f.text(0.828, 0.81, "RGB ±4", fontsize=9.6, weight="bold")
    f.text(0.828, 0.665, ("Submitted" if EN else "제출본"), color=muted, fontsize=8.5)
    f.text(0.828, 0.557, "236 / 508", color=navy, fontsize=11, weight="bold")
    f.text(
        0.828, 0.382, ("Wider range" if EN else "범위 확장"), color=muted, fontsize=8.5
    )
    f.text(0.828, 0.278, "462 / 508", color=teal, fontsize=11, weight="bold")
    save(f, "04_sensitivity")


if __name__ == "__main__":
    architecture()
    scores()
    poses()
    robustness()
