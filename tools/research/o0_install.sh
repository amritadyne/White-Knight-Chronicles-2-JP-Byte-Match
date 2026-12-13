#!/bin/sh
# Copy the -O0 functions that match (from lift_o0.py --search output) into src/game/o0/.
# usage: sh tools/research/o0_install.sh build/o0search.txt
for a in $(grep MATCH "$1" | awk '{print $1}'); do cp build/o0/best/fn_$a.c src/game/o0/; done
ls src/game/o0 | wc -l
