# pad2.py ADDR SRC OUT SECONDS SEED: random numbers of declarations before several functions of the file at once
from pad import *
import random,time
a,src,out,T0,seed=sys.argv[1],sys.argv[2],sys.argv[3],int(sys.argv[4]),int(sys.argv[5])
z=open(src).read(); i,j=cut(z,a); z=z[:j]; T=bat.target(a); random.seed(seed)
z0=z.index('fn_00b9dac4(')+9; P=[m.start() for m in re.finditer(r'(?m)^(?:static |void\*? fn_|int fn_|mstate fn_)[^;\n]*\{',z) if m.start()>z0]
# multi-line heads: a function whose parameter list spans lines
P+=[m.start() for m in re.finditer(r'(?m)^static [^;\n{]*,\n',z) if m.start()>z0]
P=sorted(set(P+[i])); print(len(P),'positions')
GOOD=[int(x) for x in os.environ.get('GOOD','488,1467').split(',')]
def mk(q):
    r=[];p0=0;n=0
    for p,c in zip(P,q):
        r.append(z[p0:p]); p0=p
        if c: r.append(''.join('extern int e%d;'%(n+k) for k in range(c))+'\n'); n+=c
    r.append(z[p0:]); return ''.join(r)
best=9999; t=time.time(); cur=None
from concurrent.futures import ThreadPoolExecutor
nw=int(os.environ.get('NW','2'))
def one(k):
    q=k[1]; b=comp1((k[0],mk(q)))[1].get('.fn_'+a); return (bat.sc(T,bat.norm(bat.parse('\n'.join(b)))) if b else 9999,q)
n=0
with ThreadPoolExecutor(nw) as ex:
    while time.time()-t<T0 and best:
        L=[]
        for k in range(nw*2):
            if cur and random.random()<.6:
                q=list(cur); 
                for _ in range(random.randint(1,2)): x=random.randrange(len(P)); q[x]=max(0,q[x]+random.choice([-20,-5,-2,-1,1,2,5,20,random.randint(1,60)]))
                if random.random()<.6: q[-1]=max(0,q[-1]+sum(cur)-sum(q))
            else:
                g=random.choice(GOOD); q=[0]*len(P)
                for _ in range(random.randint(1,3)): q[random.randrange(len(P))]+=random.randint(1,g//3)
                q[-1]=max(0,q[-1]+g-sum(q))
            L.append((seed*1000+k,q))
        for s,q in ex.map(one,L):
            n+=1
            if s<=best:
                cur=q
                if s<best: best=s; open(out,'w').write('// %d %s\n'%(s,q)+mk(q)); print(s,q,n,int(time.time()-t),flush=True)
print('end',n)
