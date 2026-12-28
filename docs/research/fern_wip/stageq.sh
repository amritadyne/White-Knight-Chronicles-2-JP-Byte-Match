cd $S; for a in "$@"; do cp qsnew/hk3_$a.cpp qout/; grep -q "^$a" qsyms.txt || grep "^$a" qsyms2.txt >> qsyms.txt; done; wc -l qsyms.txt
