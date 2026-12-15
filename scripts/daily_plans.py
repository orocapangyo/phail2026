"""Close and open the repository's daily action plans according to the Seoul calendar."""
import argparse
import os
import re
from datetime import date, datetime, timedelta
from pathlib import Path
from zoneinfo import ZoneInfo

SEOUL = ZoneInfo("Asia/Seoul")
CLOSED = "<!-- daily-plan:closed -->"
NEXT = "<!-- daily-plan:next -->"
IMPORTED = "<!-- daily-plan:imported -->"
HANDOFF = "<!-- daily-plan:handoff -->"
CHECK = re.compile(r"^(\s*)- \[([ xX])\] (.+)$")


def filename(day):
    return f"{day.isoformat()}-daily-actions.md"


def checkboxes(body):
    in_fence = False
    for line in body.splitlines():
        if line.lstrip().startswith(('```', '~~~')):
            in_fence = not in_fence
        match = CHECK.match(line)
        if match and not in_fence:
            yield match


def update_journal(path, journal, tasks):
    day = path.name[:10]
    marker = f"<!-- daily-close:{day} -->"
    body = journal.read_text()
    if marker in body:
        return
    plan_link = os.path.relpath(path, journal.parent)
    before, separator, after = body.partition("---\n\n## Entry template")
    if separator:
        # Keep the full Korean checklist and its supporting links in the daily plan.
        when = date.fromisoformat(day)
        long_date = f"{when:%B} {when.day}, {when.year}"
        level = "###" if re.search(rf"^## (?:{day}|{long_date})\b", before, re.M) else "##"
        done = sum(m[2].lower() == "x" for m in tasks)
        lines = [
            f"{level} {day} · Daily close", "", marker, "",
            f"[Daily action plan and task details (Korean)]({plan_link})", "",
            "| Status | Count |", "|---|---:|",
            f"| Completed tasks | {done} |", f"| Open tasks | {len(tasks) - done} |",
        ]
    else:
        before, separator, after = body.partition("---\n\n## 기록 양식")
        lines = [f"## {day} 연구 마감", "", marker, "", f"[당일 액션플랜]({plan_link})"]
        for completed, heading in ((True, '완료 기록'), (False, '미완료 및 이월 대상')):
            items = [m[3] for m in tasks if (m[2].lower() == 'x') == completed]
            lines.extend(("", f"**{heading} · {len(items)}개**", ""))
            for item in items:
                lines.append("- " + re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", item))
    journal.write_text(before.rstrip() + "\n\n" + "\n".join(lines).rstrip() + "\n\n" + separator + after)


def close(path, journal=None):
    body = path.read_text()
    tasks = [m for m in checkboxes(body) if HANDOFF not in m[3]]
    if journal is not None:
        update_journal(path, journal, tasks)
    if CLOSED in body:
        return
    done = sum(m[2].lower() == 'x' for m in tasks)
    path.write_text(body.rstrip() + f"\n\n## 23:00 KST 마감\n\n{CLOSED}\n"
                    f"마감 시 체크리스트 기준 완료 {done}개, 미완료 {len(tasks)-done}개. "
                    "미완료 항목은 자정에 다음 날짜 계획으로 이월한다.\n")


def open_next(previous, day):
    body = previous.read_text()
    target = previous.with_name(filename(day))
    pending = [m for m in checkboxes(body) if m[2] == ' ' and HANDOFF not in m[3]]
    if not target.exists():
        title = f"# {day.month}월 {day.day}일({'월화수목금토일'[day.weekday()]}) 액션플랜"
        items = '\n'.join(m[0] for m in pending) or '이월할 미완료 항목이 없다.'
        target.write_text(f"{title}\n\n[전일 마감 기록]({previous.name})\n\n"
                          f"공식·비공개 이미지 제출은 매 건 사용자 승인 후 접수한다. 신규 후보는 11:00, 복구 이미지는 22:00 KST에 승인을 요청한다. [제출 절차](../../SETUP.md#7-제출)\n\n"
                          f"## 이월 작업\n\n{IMPORTED}\n\n{items}\n\n## 오늘 작업\n\n"
                          f"- [ ] **다음 날 액션플랜 문서 작성** 23시에 마감하고 자정에 미완료 작업을 이월한다. {HANDOFF}\n")
    else:
        existing = target.read_text()
        if IMPORTED not in existing:
            seen = {m[3] for m in checkboxes(existing)}
            missing = [m[0] for m in pending if m[3] not in seen]
            addition = f"\n\n{IMPORTED}\n[전일 마감 기록]({previous.name})\n"
            if missing:
                addition += "\n## 전일 미완료 작업\n\n" + "\n".join(missing) + "\n"
            target.write_text(existing.rstrip() + addition)
    if NEXT not in body:
        body = '\n'.join(line.replace('- [ ]', '- [x]', 1) if HANDOFF in line else line
                         for line in body.splitlines())
        previous.write_text(body.rstrip() + f"\n\n{NEXT}\n[다음 날 액션플랜]({target.name})\n")
    return target


def reconcile(directory, now, journal=None):
    today = now.date()
    paths = sorted(p for p in directory.glob('????-??-??-daily-actions.md')
                   if p.name <= filename(today))
    if not paths:
        raise ValueError("시작할 기존 액션플랜이 필요합니다.")
    # Start at the most recent linked handoff, including a manually written next plan.
    previous = next((p for p in reversed(paths) if NEXT in p.read_text()), paths[0])
    day = date.fromisoformat(previous.name[:10])
    while day < today:
        close(previous, journal)
        day += timedelta(days=1)
        previous = open_next(previous, day)
    if now.hour >= 23:
        close(previous, journal)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('directory', type=Path)
    parser.add_argument('--journal', type=Path)
    args = parser.parse_args()
    reconcile(args.directory, datetime.now(SEOUL), args.journal)
