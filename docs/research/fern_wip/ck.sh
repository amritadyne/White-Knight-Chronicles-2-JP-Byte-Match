#!/bin/bash
# verify keep file and move to hkok
for a in "$@"; do cp $S/keep/hj_$a.cpp build/try/q_$a.cpp; o=$(python3 tools/try.py build/try/q_$a.cpp -O3 -fno-strict-aliasing -fno-exceptions 2>&1 | grep -v "^ *$" | tail -n 1 | cut -c1-300); echo "$o"; case "$o" in *MATCH*) cp $S/keep/hj_$a.cpp $S/hkok/$a.cpp; echo KEPT $a;; esac; rm -f build/try/q_$a.cpp; done
