for a in $(ls build/try/$1/ | sed -n 's/^\([0-9a-f]\{8\}\)_.*/\1/p' | sort -u); do echo "$a $(python3 $S/tx.py $a "build/try/$1/${a}_*.cpp" 1 2>&1 | tail -1 | cut -c1-100)"; done
