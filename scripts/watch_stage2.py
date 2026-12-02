"""Run hourly for the December 3 submission. A terminal report ends polling."""
import json
import os
import subprocess
from datetime import datetime
from pathlib import Path

SUBMISSION = "35e5880f40dc13b4"
BASELINE = "5809af64ff081c89"
REPEAT = "718e008d3077e0a9"
REPORT = Path(__file__).resolve().parents[1] / "Docs" / f"stage2-{SUBMISSION}.md"
TASKS = {
    "molmo.stage_2": "MolmoSpaces 표준",
    "molmo.lab_v5": "MolmoSpaces lab",
    "robolab.stage_2": "RoboLab 표준",
    "robolab.lab_v5": "RoboLab lab",
}
EXPERIMENTS = {
    "molmo.stage_2": "집기·놓기·관절 물체 조작으로 나눠 리플레이를 분류하고, 동일 장면에서 놓기 문구 유무를 비교한다.",
    "molmo.lab_v5": "lab 리플레이에서 파지 실패와 용기 들림을 구분하고, lab 물리 설정에서 그리퍼 명령 스케일만 바꿔 비교한다.",
    "robolab.stage_2": "부분 점수별로 정체된 동작 단계를 확인하고, 같은 초기 상태에서 두 모델의 동작 청크와 첫 파지 시점을 비교한다.",
    "robolab.lab_v5": "lab 실패를 과제별로 묶고 같은 관측에서 두 모델의 카메라 입력, 파지 및 해제 시점을 비교한다.",
}


def status(submission):
    raw = subprocess.check_output([
        str(Path.home() / ".local/bin/positronic"), "eval", "status",
        f"--id={submission}", "--json",
    ], timeout=90)
    return json.loads(raw)


def scores(run):
    rows = {row["eval"]: row for row in run["evals"]}
    result = {}
    for key in TASKS:
        row = rows[key]
        episodes = row["episodes"]
        if row["status"] != "finished" or not episodes["total"] or episodes["done"] != episodes["total"]:
            raise ValueError(f"Incomplete score for {key}")
        result[key] = (float(row["scores"]["primary"]) * 100, episodes["total"])
    return result


def comparison(current, best, repeat):
    rows = []
    gains = {}
    totals = [0.0, 0.0, 0.0]
    count = 0
    for key, title in TASKS.items():
        score, n = current[key]
        if n != best[key][1] or n != repeat[key][1]:
            raise ValueError(f"Different episode counts for {key}")
        values = [score, best[key][0], repeat[key][0]]
        for i, value in enumerate(values):
            totals[i] += n * value
        count += n
        delta = score - values[1]
        gains[key] = n * delta
        rows.append(f"| {title} | {n} | {score:.2f}% | {values[1]:.2f}% | {values[2]:.2f}% | {delta:+.2f} |")
    score, base, rep = [v / count for v in totals]
    focus = min(gains, key=gains.get)
    strongest = max(gains, key=gains.get)
    return [
        "| 평가 | 회차 수 | MolmoBot | 기존 최고 | 동일 기준 모델 재제출 | 최고 대비 차이(%p) |",
        "|---|---:|---:|---:|---:|---:|", *rows,
        f"| **Total** | {count} | **{score:.2f}%** | {base:.2f}% | {rep:.2f}% | **{score-base:+.2f}** |",
        "", f"기존 최고 대비 전체 점수 차이에 대한 기여는 {TASKS[focus]}에서 {gains[focus]/count:+.2f}%p, "
        f"{TASKS[strongest]}에서 {gains[strongest]/count:+.2f}%p였다. 기존 모델 두 번의 Total 차이는 {abs(base-rep):.2f}%p였다. "
        "두 번의 실행만으로 점수 변동의 신뢰구간을 정할 수 없다.",
        "", "## 다음 연구 계획", "",
        f"1. 기존 최고 대비 기여가 가장 낮은 {TASKS[focus]}를 먼저 조사한다. {EXPERIMENTS[focus]}",
        "2. 두 모델을 동일한 미사용 장면·카메라 순서로 평가하고 관측 전송부터 15초 제한을 적용한다. 과제별 성공, 부분 점수, 시간 초과를 따로 기록한다.",
        f"3. {TASKS[strongest]}를 포함한 네 항목의 회귀를 확인한다. 같은 조건에서 에피소드 수로 가중한 로컬 점수가 기존 최고를 넘는 후보만 다음 제출 대상으로 삼는다.",
    ]


def main():
    if REPORT.exists():
        return
    run = status(SUBMISSION)
    state = run["status"]
    print(datetime.now().astimezone().isoformat(), SUBMISSION, state, flush=True)
    if state == "finished":
        body = comparison(scores(run), scores(status(BASELINE)), scores(status(REPEAT)))
    elif state in {"failed", "cancelled", "canceled", "error", "aborted", "terminated"}:
        body = ["공식 종료 상태 " + state, "", *[
            f"- {r['eval']} — {r['status']} ({r['episodes']['done']}/{r['episodes']['total']})" for r in run["evals"]
        ], "", "다음 실험에서는 종료된 평가의 로그에서 최초 오류와 시각을 확인한다. 해당 관측을 복제본당 12세션으로 재생해 원인을 재현한 뒤 전체 로컬 평가를 다시 수행한다."]
    else:
        return
    lines = [f"# MolmoBot-DROID 공식 평가 {SUBMISSION}", "", datetime.now().astimezone().isoformat(), "", *body,
             "", f"[공식 리플레이](https://competition.phail.ai/replay?board=competition.sim_stage_2_v5&submission={SUBMISSION})"]
    temp = REPORT.with_suffix(".md.tmp")
    temp.write_text("\n".join(lines) + "\n")
    os.replace(temp, REPORT)


if __name__ == "__main__":
    main()
