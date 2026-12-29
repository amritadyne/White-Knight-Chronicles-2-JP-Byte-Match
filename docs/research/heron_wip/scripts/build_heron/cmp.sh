# side by side, only differing lines
for a in $*; do [ -f build/try/ti/$a.cpp ] && python3 build/heron/all.py -n 1 build/try/ti/$a.cpp 2>/dev/null | grep -v "error\|In function\|In constr\|In member" | cut -c1-54|awk 'NR<3||substr($0,1,26)!=substr($0,28,26)&&n++<'${N:-44}| paste - - | expand -t 58 ; done
