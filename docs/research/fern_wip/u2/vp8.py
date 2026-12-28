import bat,os,itertools,re
from swd import *
from multiprocessing.pool import ThreadPool
S=os.environ['S'];T=bat.target('00c38a88'); s=open(S+'/vq_g18.cpp').read()
UC=re.search(r'  GV_AI static T\* ucopy\(.*',s)[0]
C='ucopy(pw, l, w.p + n);'; assert C in s
A=['pw','w.p','base(w)','base_(w)']
D=[]
for a in A:
    for b in A:
        for f in ('X(%s, l, %s + n);','{ T* d = %s + n; X(%s, l, d); }','{ T* const d = %s + n; X(%s, l, d); }','X(%s, l, &%s[n]);','X(%s, l, (T*)((char*)%s + n * sizeof(T)));','X(%s, l, n + %s);'):
            D.append(f%(a,b))
SG=[('T* d','T* nx = d; '),('T* const d0','T* d = d0; T* nx = d; '),('T* const d0','T* d = d0; T* nx = d0; '),('T* nx','T* d = nx; '),('void* d0','T* d = (T*)d0; T* nx = d; '),('T* d','const T* nx0 = d; T* nx = (T*)nx0; ')]
CT=['for (; nx != d; nx++) destroy1(nx);','destroy(nx, d);','destroyx(nx, d);','for (; nx != d; ++nx) nx->~T();']
J=[]
for i,(p,h) in enumerate(SG):
  for k,c in enumerate(CT):
    u='\n  GV_AI static T* ucopy1('+'T* a, T* b, '+p+') { '+h+'try { for (; a != b; a++, d++) construct(d, *a); } catch (...) { '+c+' throw; } return d; }'
    for m,d in enumerate(D):
        if i+k and m%6 and m%7: continue
        J.append((i,k,m,s.replace(UC,UC+u).replace(C,d.replace('X(','ucopy1('))))
print(len(J))
def f(t):
    n,x=t; r=compf('8insert_nE',n,x[-1],['-O2']); return ((bat.sc(T,r[1]) if r!='x' else 9999),)+x
R=sorted(ThreadPool(4).map(f,list(enumerate(J)))); print([x[:4] for x in R[:12]]); open(S+'/vp8.cpp','w').write(R[0][4]); print(ERR[:1], D[R[0][3]])
