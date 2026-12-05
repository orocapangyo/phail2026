#!/usr/bin/env bash
set -euo pipefail
repo=$(git -C "$(dirname "$0")" rev-parse --show-toplevel)
cd "$repo"
exec 9>"$(git rev-parse --absolute-git-dir)/daily-plans.lock"
flock 9
git fetch --quiet origin refs/heads/main:refs/remotes/origin/main
temp=$(mktemp -d)
checkout="$temp/checkout"
cleanup() {
    git worktree remove --force "$checkout" 2>/dev/null || true
    rmdir "$temp" 2>/dev/null || true
}
trap cleanup EXIT
git worktree add --quiet --detach "$checkout" origin/main
plans=Docs/superpowers/plans
python3 "$checkout/scripts/daily_plans.py" "$checkout/$plans" --journal "$checkout/Docs/JOURNAL.md"
git -C "$checkout" add -- "$plans" Docs/JOURNAL.md
if ! git -C "$checkout" diff --cached --quiet; then
    git -C "$checkout" diff --cached --check
    git -C "$checkout" commit -qm '한국시간 기준 일일 액션플랜 마감 및 이월'
    git -C "$checkout" push origin HEAD:refs/heads/main
fi
if [[ $(git branch --show-current) == main ]] && git diff --quiet && git diff --cached --quiet && git merge-base --is-ancestor HEAD origin/main; then
    git merge --ff-only --quiet origin/main
fi
