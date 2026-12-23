for a in "$@"; do echo "== $a"; python3 tools/try.py build/try/ke/$a.cpp -d | cut -c1-108 | sed 's/^\(.\) [0-9a-f]* /\1 /;s/| [0-9a-f]* /| /;s/#[^|]*//g;s/  */ /g'|grep "^[!~]"|head -${N:-30}; done
