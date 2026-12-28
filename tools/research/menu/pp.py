import itertools,re,sys,subprocess
sys.path.insert(0,'tools/research/menu')
import fast
from concurrent.futures import ThreadPoolExecutor
f,old=sys.argv[1],sys.argv[2]; lim=int(sys.argv[3]) if len(sys.argv)>3 else 99999
s=open(f).read(); assert s.count(old)==1,s.count(old)
L=[x.strip()+';' for x in old.split(';') if x.strip()]
def sc(p):
    t=s.replace(old,' '.join(p)); o=fast.run(t); v=[float(x) for x in re.findall(r'(?<![\w.])\d\.\d+',o)]; return (0.0 if '1/1 match' in o else min(v) if v else 9.0,' '.join(p),t)
P=list(itertools.permutations(L))[:lim]
best=9
with ThreadPoolExecutor(3) as ex:
    for r in ex.map(sc,P):
        if r[0]<best: best=r[0]; print(r[0],r[1],flush=True); open(f+'.pp','w').write(r[2])
        if best==0: break
