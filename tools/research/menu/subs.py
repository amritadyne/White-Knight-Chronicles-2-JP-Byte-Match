# subs.py FILE 'a' 'b' ... : each arg is OLD=>NEW1||NEW2..; try the whole product, keep the best in FILE.pp
import itertools,re,sys
sys.path.insert(0,'build/heron')
import fast
from concurrent.futures import ThreadPoolExecutor
f=sys.argv[1]; s=open(f).read(); G=[]
for x in sys.argv[2:]:
    o,n=x.split('=>',1); assert o in s,o; G.append([(o,o)]+[(o,y) for y in n.split('||')])
def sc(c):
    t=s
    for o,n in c: t=t.replace(o,n)
    r=fast.run(t); v=[float(x) for x in re.findall(r'(?<![\w.])\d\.\d+',r)]
    return (0.0 if '1/1 match' in r else min(v) if v else 9.0),c,t
b=9
with ThreadPoolExecutor(3) as ex:
    for v,c,t in ex.map(sc,itertools.product(*G)):
        if v<b: b=v; print(v,[n for o,n in c],flush=True); open(f+'.pp','w').write(t)
