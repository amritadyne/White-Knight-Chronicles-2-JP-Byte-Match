Y=$(grep -oE '^// as \.\S+' $1 | tail -1 | sed 's/.*\.//'); echo; python3 $S/dst.py ${3:-0104f854} $1 $Y -O2 | cut -c1-${4:-220} | head -${2:-60}
