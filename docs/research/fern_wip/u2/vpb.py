from vax import *
T=bat.target('00c393c0'); ks=list(AX); rr=random.Random(int(sys.argv[1])); L=[dict((k,rr.randrange(len(AX[k])) if rr.random()<.4 else 0) for k in ks) for _ in range(int(sys.argv[2]))]
random.Random(int(sys.argv[1])).shuffle(L); L=L[:int(sys.argv[2])]
def f(j):
    i,c=j; r=compf('fn_00c393c0',i,pb(c),['-O2']); return (bat.sc(T,r[1]) if r!='x' else 9999,c)
R=ThreadPool(4).map(f,list(enumerate(L))); R.sort(key=lambda x:x[0]); print(R[:4]); print(ERR[:1])
from collections import defaultdict
for k in ks:
    d=defaultdict(lambda:9999)
    for v,c in R: d[c[k]]=min(d[c[k]],v)
    print(k,dict(d))
