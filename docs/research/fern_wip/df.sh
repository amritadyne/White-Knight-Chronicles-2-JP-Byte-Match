N=${N:-24}; for a in "$@"; do echo "== $a"; python3 tools/try.py build/try/ke/$a.cpp -d | cut -c1-108| grep "^[!~]" | grep -v "bl 0x"| sed 's/<TOC16 .toc>//;s/  */ /g' |head -$N; done
