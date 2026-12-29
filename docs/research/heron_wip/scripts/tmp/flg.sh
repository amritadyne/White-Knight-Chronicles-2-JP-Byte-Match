a=$1; shift
for x in "$@"; do echo "$(python3 tools/try.py build/heron/uk/$a.cpp -d $x 2>/dev/null | grep -c '^!')  $x"; done
