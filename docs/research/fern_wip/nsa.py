import os,re,sys
sys.argv=['x','0','0']
import tr1,sweep
from concurrent.futures import ThreadPoolExecutor
done=set(open(os.environ['S']+'/m_now.txt').read().split())
lines=[l.split() for l in open(os.environ['S']+'/tr1.out') if re.match('[0-9a-f]{8} ',l)]
def best(k):
    # last variants of every module: score one, flags swapped by hand
    L=[(l,s) for s,l in tr1.A[k].items()][-12:]
    return L
ks=[l[0] for l in lines if l[1].replace('.','').isdigit() and float(l[1])<=130]
jobs=[(k,i,l,s) for k in ks for i,(l,s) in enumerate(best(k))]
res={}
for fl in (['-O3'],['-O3','-fno-strict-aliasing']):
    sweep.flags(fl)
    with ThreadPoolExecutor(4) as p: res[len(fl)]=list(p.map(sweep.one,[(k,(800 if len(fl)==1 else 820)+i,l,s) for k,i,l,s in jobs]))
for k in ks:
    a=min(r[0] for j,r in zip(jobs,res[1]) if j[0]==k); b=min(r[0] for j,r in zip(jobs,res[2]) if j[0]==k)
    if b<=a: print(k,a,'->',b,'*' if b<a else '')
