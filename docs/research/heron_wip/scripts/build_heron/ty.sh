# ty.sh FILE SED...: compiles FILE with each sed edit, prints the asm diff
f=$1; shift; i=0
for s in "$@"; do i=$((i+1)); sed -E "$s" $f > build/try/g/ty_$i.cpp; echo "== $s"; python3 tools/research/tpl.py build/try/g/ty_$i.cpp -1 -d 2>&1 | grep -E '^\*|error|match'; rm build/try/g/ty_$i.cpp; done
