cd /home/user/land; N=$1; G=$2
python3 $S/docs04.py $G || exit 1
[ $(wc -l < HANDOFF.md) -le 200 ] || { echo handoff long; exit 1; }
git add -A docs src config tools HANDOFF.md
git status --short | grep -iE "elf|pkg|Game Files" | grep -v elf_facts && exit 1
while [ $(date -u +%H%M) -lt 0400 ]; do sleep 5; done
timeout 7100 python3 tools/land.py "$N functions match: $G Havok functions written by hand" "Constructor, finish and destructor pairs up to 512 bytes and the small
singles of 0xc80000-0x1000000, with fnv_decomp (CC0) as a reference for
statement order where the file says so.

Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01TPiVXshgwSQKqHni9eSDe1" > build/land.out 2>&1
tail -1 build/land.out
