# ord.sh FILE "a b c": puts the f<n>=0 lines of FILE in this order, shows the diff
python3 - "$1" "$2" <<'P'
import sys,re
s=open(sys.argv[1]).read(); w=sys.argv[2].split(); L=[x for x in s.split('\n')]
idx=[i for i,l in enumerate(L) if re.match(r'(f\d+|\w+\[?\d*\]?) ?= ?[-\d.xf]+;$|\w+\.clear\(\);$',l)]
have={re.sub(r'[ =(].*|\.clear.*','',L[i]).lstrip('f'):L[i] for i in idx}
new=[have.pop(k) for k in w]+list(have.values())
for i,l in zip(idx,new): L[i]=l
open('build/try/g/ord.cpp','w').write('\n'.join(L))
P
python3 tools/research/tpl.py build/try/g/ord.cpp -1 -d 2>&1 | grep -E '^\*|error|match'
