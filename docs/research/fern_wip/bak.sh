cd /home/user/White-Knight-Chronicles-2-JP-Byte-Match
D=docs/research/fern_wip; cp $S/pl/*.cpp $D/pl/; cp $S/hkok/*.cpp $D/hkok/; for g in "$S"/keep/*.cpp; do echo $g; done | xargs cp -t $D/keep/; for g in "$S"/*.py "$S"/*.sh "$S"/*.body; do echo $g; done | xargs cp -t $D/; for g in "$S"/gm/*; do echo $g; done | xargs cp -t $D/gm/; cp $S/u2/*.py $S/u2/*.cpp $S/u2/*.sh $D/u2/; mkdir -p $D/rtok $D/qout; rm -f $D/qout/*; cp $S/qout/*.cpp $D/qout/; cp $S/rtok/*.cpp $D/rtok/
mkdir -p $D/ltok; cp $S/ltok/*.cpp $D/ltok/; git checkout -q -- progress; git add $D; git ls-files | grep -iE "elf|pkg|Game Files" | grep -v tools/elf_facts.py
git commit -qm "Fern: work in progress backup

Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01TPiVXshgwSQKqHni9eSDe1"; git push -q origin HEAD 2>&1 | tail -2; git log --oneline | head -1
