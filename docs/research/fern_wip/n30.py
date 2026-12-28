import os,re,itertools,swd,bat
from multiprocessing.pool import ThreadPool
S=os.environ['S']; s=open(S+'/c9i.cpp').read(); T=bat.target('00c9d710')
fl=['-O3','-fno-strict-aliasing','-fno-exceptions']
k=s.index('static inline int digits'); e=s.index('\n',k)
L0=s[k:e]; print(L0)
RU=['v = v * base + d;','v = d + v * base;','v = base * v + d;','v = v * base; v = v + d;','{ U8 t = v * base; v = t + d; }']
DT=['u32 d;','int d;','U8 d;','u8 d;','u32 d = 0;']
CO=["c - '0'","(u32)(c - '0')","(u32)c - '0'"]
OU=['out = v; return i;','int r = i; out = v; return r;','out = v; out = v; return i;','if (1) out = v; return i;','long long w = v; out = w; return i;']
IN=['U8 v = 0;','register U8 v = 0;','U8 v = 0, o = 0;','int st = i; U8 v = 0;','U8 v = (U8)0L;','U8 v = false;']
fs=[];nm=[]
for a,b,c,d,f in itertools.product(range(5),range(5),range(3),range(5),range(6)):
    l=L0.replace('v = v * base + d;',RU[a]).replace('u32 d;',DT[b])
    if b==1: l=l.replace('d >= base','(u32)d >= base')
    if c: l=re.sub(r"c - ('.')",(r"(u32)(c - \1)" if c==1 else r"(u32)c - \1"),l)
    l=l.replace('out = v; return i;',OU[d]).replace('U8 v = 0;',IN[f])
    if l==L0 and (a or b or c or d or f): continue
    fs.append(s[:k]+l+s[e:]); nm.append((a,b,c,d,f))
def g(t):
    q=swd.compf('fn_00c9d710',t[0],t[1],fl)
    if q=='x': return (9999,t[0],'')
    I=q[1]; 
    return (bat.sc(T,I),t[0],len(I))
import random; random.seed(1)
ix=[i for i in range(len(fs)) if sum(x>0 for x in nm[i])<=2]
R=sorted(ThreadPool(4).map(g,[(i,fs[i]) for i in ix]))
for r in R[:6]: print(r,nm[r[1]])
if R[0][0]<2: open(S+'/c9j.cpp','w').write(fs[R[0][1]])
