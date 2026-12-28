import bat,os,itertools,re
from swd import *
from multiprocessing.pool import ThreadPool
S=os.environ['S'];T=bat.target('00c38a88'); s=open(S+'/vq_g18.cpp').read()
UC=re.search(r'  GV_AI static T\* ucopy\(.*',s)[0]; print(UC)
IT=['for (; a != b; a++, d++) construct(d, *a);','for (; a != b; ++d, ++a) construct(d, *a);','while (a != b) { construct(d, *a); ++d; ++a; }']
SG=[('T* d','T* nx = d; '),('T* d','T* const nx0 = d; '),('T* const d0','T* d = d0; T* nx = d; '),('T* const d0','T* d = d0; T* nx = d0; '),('T* const d0','T* nx = d0; T* d = nx; '),('T* nx','T* d = nx; '),('T* const nx0','T* d = nx0; '),('T* d','const T* nx0 = d; T* nx = (T*)nx0; '),('void* d0','T* d = (T*)d0; T* nx = d; '),('void* d0','T* nx = (T*)d0; T* d = nx; '),('void* d0','T* nx = (T*)d0; T* d = (T*)d0; '),('T* d','u32 nx0_ = (u32)d; ')]
CT=['for (; nx != d; nx++) destroy1(nx);','while (nx != d) destroy1(nx++);','destroy(nx, d);','destroyx(nx, d);','for (; nx != d; ++nx) nx->~T();','for (T* q = nx; q != d; ++q) destroy1(q);']
RT=['return d;','T* const r = d; return r;']
C1='p = ucopy(f, pw, nv);'; assert C1 in s
J=[]
for i,(p,h) in enumerate(SG):
  for j,t in enumerate(IT):
    for k,c in enumerate(CT):
      for l,rt in enumerate(RT):
        if 'nx0 ' in h or 'nx0' in p:
            if 'T* nx =' not in h: c='for (T* nx = nx0; nx != d; ++nx) destroy1(nx);' if k%2==0 else 'for (T* nx = nx0; nx != d; ++nx) nx->~T();'
            if k>1 and 'T* nx =' not in h: continue
        if 'nx0_' in h:
            if k>1: continue
            c='for (T* nx = (T*)nx0_; nx != d; ++nx) destroy1(nx);' if k==0 else 'T* nx = (T*)nx0_; destroy(nx, d);'
        u='  GV_AI static T* ucopy%s(T* a, T* b, '+p+') { '+h+'try { '+t+' } catch (...) { '+c+' throw; } '+rt+' }'
        for m in (0,1):
            z=s.replace(UC,u%''+'\n  GV_AI static void ufillq();' if m==0 else UC+'\n'+u%'1'+'\n')
            if m: z=z.replace(C1,'p = ucopy1(f, pw, nv);')
            J.append((i,j,k,l,m,z))
print(len(J))
def f(t):
    n,x=t; r=compf('8insert_nE',n,x[-1],['-O2']); return ((bat.sc(T,r[1]) if r!='x' else 9999),)+x
R=sorted(ThreadPool(4).map(f,list(enumerate(J)))); print([x[:6] for x in R[:12]]); open(S+'/vp7.cpp','w').write(R[0][6]); print(ERR[:1])
