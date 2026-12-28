export S=/tmp/claude-0/s/551377546439/scratchpad;cd /home/user/White-Knight-Chronicles-2-JP-Byte-Match;export PYTHONPATH=tools:$S:$S/u2
i=$2; for a in $3; do i=$((i+1)); ls $S/fam_${a}*_000.cpp >/dev/null 2>&1 || PLAT=6 python3 $S/u2/fz.py $1 $i $a 2>&1 | tail -1 | cut -c1-330; done
