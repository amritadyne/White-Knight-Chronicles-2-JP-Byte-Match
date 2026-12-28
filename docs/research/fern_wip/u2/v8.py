import sys,os;sys.argv=['x','1','1']
exec(open(os.environ['S']+'/u2/v5.py').read().split('P=ThreadPool')[0])
one=[(k,v) for k in AX if k!='site' for v in range(len(AX[k])) if v!=B0[k]]+[('site',B0['site']^(1<<b)) for b in range(12)]
J=[]
for k,v in one:
    c=dict(B0);c[k]=v
    try: J+=[(a,(k,v),src(c,a,t)) for a,t in FL if a in('00c32b8c','00c30a08')]
    except AssertionError: pass
def g(t):
    i,(a,k,s)=t; r=compf('8insert_nE',i,s,['-O2']); return a,k,bat.sc(T[a],r[1]) if r!='x' else 999
R=ThreadPool(4).map(g,list(enumerate(J)));D={}
for a,k,s in R: D.setdefault(k,{})[a]=s
print(sorted((sum(d.values()),k,d) for k,d in D.items())[:8])
