# backup.sh MESSAGE: commit the working tree (tracked + tools/*.py) to the work branch only, HEAD untouched
set -e
B=claude/gallant-ramanujan-mn3yum
export GIT_INDEX_FILE=$(mktemp -u); git read-tree HEAD; git add -u; git add tools/beam.py tools/forms.py tools/research/libmap.py include/wkc2_ppu.h include/squirrel src/game docs/research/fern_wip
T=$(git write-tree); P="-p HEAD"
git ls-files | grep -iE "elf|pkg|Game Files" | grep -v "^tools/\|^config/\|^src/\|README" || true
O=$(git ls-remote origin refs/heads/$B | cut -f1); if [ -n "$O" ]; then git fetch -q origin $B; [ "$O" = "$(git rev-parse HEAD)" ] || P="$P -p $O"; fi
C=$(printf '%s\n\nCo-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01TPiVXshgwSQKqHni9eSDe1\n' "$1" | git commit-tree $T $P)
git push -q origin $C:refs/heads/$B && echo pushed $C; git show --stat --format=%s $C | tail -5
