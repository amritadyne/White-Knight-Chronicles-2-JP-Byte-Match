# src.sh ADDR: the source of a matched function (its file from HEAD's first line mentioning a body)
f=$(grep -lE "fn_$1\([^;{}]*\) *\{|_$1::~?\w+\([^;{}]*\)[^;{}]*\{" -r src/game src/perm src/lift src/gen src/usa src/cls 2>/dev/null | head -1); echo "// $f  FLAGS: $(grep -h "^$f " config/flags*.txt | cut -d" " -f2-)"; [ -n "$f" ] && { if [ $(wc -c < $f) -lt 5000 ]; then grep -v "^//\|^$" $f; else python3 - $f $1 <<'P'
import sys,re
t=open(sys.argv[1]).read();a=sys.argv[2]
for m in re.finditer(r'^(?:static |extern )?(?:struct|class|union) [^\n]*?%s[^\n]*\{.*?^\};|^(?:static |extern )[^\n]*%s[^\n]*;'%(a,a),t,re.S|re.M): print(m.group(0))
m=re.search(r'^[^\n;]*%s\([^;{}]*\)[^;{}]*\{(?:[^\n]*\}|.*?^\}) *$'%a,t,re.S|re.M); print(m.group(0) if m else '??')
P
fi; }
