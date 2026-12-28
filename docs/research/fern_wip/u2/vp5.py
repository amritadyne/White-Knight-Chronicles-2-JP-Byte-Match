import bat,os,itertools
from swd import *
from multiprocessing.pool import ThreadPool
S=os.environ['S'];T=bat.target('00c38a88'); s=open(S+'/vs2.cpp').read()
O='T* nv = allocate(cap); T* p = nv;'; assert O in s
UC='GV_AI static T* ucopy(T* a, T* b, T* d) { T* nx = d; try { for (; a != b; a++, d++) construct(d, *a); } catch (...) { for (; nx != d; nx++) destroy1(nx); throw; } return d; }'; assert UC in s
UF='return (T*)((char*)p + n * sizeof(T)); }'; assert UF in s
OV=[O,'T* const nv = allocate(cap); T* p = nv;','T* nv = allocate(cap); T* const n0 = nv; T* p = n0;','T* nv = allocate(cap); T* p; p = nv;','T* p = allocate(cap); T* nv = p;','T* p = allocate(cap); T* const nv = p;','u32 nv_ = (u32)allocate(cap); T* nv = (T*)nv_; T* p = nv;','const T* nv_ = allocate(cap); T* nv = (T*)nv_; T* p = nv;','const T* nv_ = allocate(cap); T* nv = (T*)nv_; T* p = (T*)nv_;','T* nv = allocate(cap); T* p = (T*)(u32)nv;','T* nv; nv = allocate(cap); T* p = nv;','T* nv = 0; nv = allocate(cap); T* p = nv;']
UCV=[UC]
b0='try { for (; a != b; a++, d++) construct(d, *a); } catch (...) { for (; nx != d; nx++) destroy1(nx); throw; } return d; }'
UCV+=['GV_AI static T* ucopy(T* a, T* b, T* d) { T* const nx0 = d; '+b0.replace('for (; nx != d;','for (T* nx = nx0; nx != d;'),
'GV_AI static T* ucopy(T* a, T* b, T* const d0) { T* d = d0; T* nx = d; '+b0,'GV_AI static T* ucopy(T* a, T* b, T* const d0) { T* d = d0; T* nx = d0; '+b0,
'GV_AI static T* ucopy(T* a, T* b, T* d) { const T* nx0 = d; T* nx = (T*)nx0; '+b0,
'GV_AI static T* ucopy(T* a, T* b, T* nx) { T* d = nx; '+b0,
'GV_AI static T* ucopy(T* a, T* b, void* d0) { T* d = (T*)d0; T* nx = d; '+b0,
'GV_AI static T* ucopy(T* a, T* b, void* d0) { T* d = (T*)d0; T* nx = (T*)d0; '+b0,
'GV_AI static T* ucopy(T* a, T* b, u32 d0) { T* d = (T*)d0; T* nx = (T*)d0; '+b0,
UC.replace('return d;','T* const r = d; return r;'),UC.replace('return d;','T* r = d; return r;')]
PC=['p = ucopy(f, pw, nv); { T* const p1 = p;','T* const p1 = p = ucopy(f, pw, nv); {','{ T* const p1 = ucopy(f, pw, nv); p = p1;','{ T* p2 = ucopy(f, pw, nv); T* const p1 = p2; p = p2;'];assert PC[0] in s
J=[]
for i,a in enumerate(OV):
  for j,b in enumerate(UCV):
    for k in (0,1):
      for l,c in enumerate(PC):
        z=s.replace(O,a).replace(UC,b).replace(PC[0],c)
        if 'u32 d0' in b: z=z.replace('ucopy(f, pw, nv)','ucopy(f, pw, (u32)nv)').replace('ucopy(w.p, l, p)','ucopy(w.p, l, (u32)p)').replace('ucopy(w.p, l, w.p + n)','ucopy(w.p, l, (u32)(w.p + n))').replace('old, old)','old, (u32)old)')
        if k: z=z.replace(UF,'return p + n; }')
        J.append((i,j,k,l,z))
def f(t):
    n,(i,j,k,l,z)=t; r=compf('8insert_nE',n,z,['-O2']); return (bat.sc(T,r[1]) if r!='x' else 9999,i,j,k,l,z)
R=sorted(ThreadPool(3).map(f,list(enumerate(J)))); print(len(R),[x[:5] for x in R[:12]]); open(S+'/vp5.cpp','w').write(R[0][5]); print(ERR[:1])
