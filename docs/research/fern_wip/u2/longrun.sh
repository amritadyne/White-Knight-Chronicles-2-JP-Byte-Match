export S=/tmp/claude-0/s/551377546439/scratchpad;cd /home/user/White-Knight-Chronicles-2-JP-Byte-Match;export PYTHONPATH=tools:$S:$S/u2
i=20
for a in 002063b8 00bee708 00bf0320 00203b00 00204d10; do i=$((i+1)); PLAT=$1 python3 $S/u2/fx.py $2 $i $a; done
