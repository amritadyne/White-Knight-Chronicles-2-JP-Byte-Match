import bat,os,itertools
from swd import *
from multiprocessing.pool import ThreadPool
S=os.environ['S'];T=bat.target('00c38a88'); s=open(S+'/vs2.cpp').read()
O='p = ucopy(f, pw, nv); { T* const p1 = p; p = ufill(p1, n, tmp); }'; assert O in s
UN='GV_AI static void ufilln(T* p, u32 n, const T& v) { T* a = p; try { for (; 0 < n; --n, ++a) construct(a, v); } catch (...) { for (; p != a; ++p) destroy1(p); throw; } }'; assert UN in s
UF='GV_AI static T* ufill(T* p, u32 n, const T& v) { ufilln(p, n, v); return (T*)((char*)p + n * sizeof(T)); }'; assert UF in s
PO=[O,'T* const p1 = p = ucopy(f, pw, nv); p = ufill(p1, n, tmp);','T* const p1 = ucopy(f, pw, nv); p = p1; p = ufill(p1, n, tmp);','p = ucopy(f, pw, nv); p = ufill(p, n, tmp);','T* p1 = ucopy(f, pw, nv); p = p1; p = ufill(p1, n, tmp);','{ T* const p1 = ucopy(f, pw, nv); p = p1; ufilln(p1, n, tmp); p = p1 + n; }','p = ucopy(f, pw, nv); ufilln(p, n, tmp); p += n;']
UNs=[UN]+[UN.replace('ufilln(T* p,','ufilln(T* const p0,').replace('{ T* a = p;',x) for x in ('{ T* a = p0; T* p = p0;','{ T* p = p0; T* a = p;','{ T* p = p0; T* a = p0;')]+[UN.replace('ufilln(T* p,','ufilln(T* a,').replace('T* a = p;','T* p = a;'),UN.replace('ufilln(T* p,','ufilln(T* const p,').replace('for (; p != a; ++p) destroy1(p);','for (T* q = p; q != a; ++q) destroy1(q);'),UN.replace('for (; p != a; ++p) destroy1(p);','destroyx(p, a);'),UN.replace('for (; p != a; ++p) destroy1(p);','for (; p != a; ++p) p->~T();'),UN.replace('for (; p != a; ++p) destroy1(p);','for (T* q = p; q != a; ++q) q->~T();')]
UFs=[UF]+['GV_AI static T* ufill(%s p, u32 n, const T& v) { %s }'%(a,b) for a in ('T*','T* const') for b in ('ufilln(p, n, v); return p + n;','T* q = p + n; ufilln(p, n, v); return q;','ufilln(p, n, v); p2_;')]
UFs=[x for x in UFs if 'p2_' not in x]
J=[(i,j,k,s.replace(O,a).replace(UN,b).replace(UF,c)) for i,a in enumerate(PO) for j,b in enumerate(UNs) for k,c in enumerate(UFs)]
def f(t):
    n,(i,j,k,z)=t; r=compf('8insert_nE',n,z,['-O2']); return (bat.sc(T,r[1]) if r!='x' else 9999,i,j,k,z)
R=sorted(ThreadPool(3).map(f,list(enumerate(J)))); print(len(R),[x[:4] for x in R[:12]]); open(S+'/vp4.cpp','w').write(R[0][4])
