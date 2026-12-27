# minz.py SOLVED BASE: takes back the search's changes one by one (statement diff) while the template stays exact
import sys,re,difflib,os; sys.path.insert(0,'tools/research/menu'); import vary
from concurrent.futures import ThreadPoolExecutor
S,B=(open(f).read() for f in sys.argv[1:3]); a=re.search(r'// for: (\w+)',S)[1]; S=S.replace('fn_@A','fn_'+a); B=vary.resolve(B).replace('fn_@A','fn_'+a)
tok=lambda s:re.findall(r'[^;{}]*[;{}]|[^;{}]+$',s)
x,y=tok(S),tok(B)
ops=[o for o in difflib.SequenceMatcher(None,x,y,autojunk=False).get_opcodes() if o[0]!='equal']
def build(R):
    o=[];p=0
    for k,(t,i1,i2,j1,j2) in enumerate(ops):
        o+=x[p:i1]; o+=(y[j1:j2] if k in R else x[i1:i2]); p=i2
    return ''.join(o+x[p:])
R=set(); print(len(ops),'changes')
with ThreadPoolExecutor(3) as ex:
    ok=[k for k,z in enumerate(ex.map(lambda k:vary.score(build({k}))[0],range(len(ops)))) if z==0]
R=set(ok)
if vary.score(build(R))[0]!=0:
    R=set()
    for k in ok:
        if vary.score(build(R|{k}))[0]==0: R.add(k)
for k,(t,i1,i2,j1,j2) in enumerate(ops):
    if k not in R: print('NEEDED',''.join(x[i1:i2])[:200].strip(),' <=was= ',''.join(y[j1:j2])[:200].strip())
o='build/try/ti/done/%s.cpp'%a; r=build(R)
if vary.score(r)[0]==0: open(o,'w').write(r); print('written')
