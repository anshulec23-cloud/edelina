#!/bin/bash
# save.sh FILE... : check sealed niche files, log progress (file names only), commit and push. Prints no contents.
set -e
cd "$(git -C "$(dirname "$0")" rev-parse --show-toplevel)"
for f in "$@"; do
  case "$f" in *..*) echo "path not allowed"; exit 1;; world/sealed/niches/*) ;; *) echo "path not allowed"; exit 1;; esac
done
python3 code/niches.py check "$@"
exec 9>.git/world.lock; flock 9
git add -- "$@"
if git diff --cached --quiet -- "$@"; then echo "nothing new to save"; exit 0; fi
for f in "$@"; do echo "| $(date -u +%Y-%m-%dT%H:%MZ) | ${f#world/sealed/niches/} |" >> world/PROGRESS.md; done
git commit -q -F - -- world/PROGRESS.md "$@" <<M
Niche research: save $(for f in "$@"; do basename "$f"; done | paste -sd' ')

Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01JuKSgSsb3g8GyHJCCxUq79
M
for i in 1 2 3 4; do
  if git push -q origin HEAD 2>/dev/null; then echo "saved and pushed"; exit 0; fi
  sleep $((2 ** i))
done
echo "saved; push failed"
