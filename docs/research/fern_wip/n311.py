import os,re; S=os.environ['S']; from kp import *
s=open(S+'/w12.cpp').read()
s=s.replace('u32 sd; u32 st, ex, fl, pr, wi, a, b; Lc_00bae268* loc;','u32 sd; u32 st, ex, fl, pr, wi; Ia_00bae268* ar; void* cl; Lc_00bae268* loc; void clear(int s, bool r) __asm__("fn_00bae3b8"); void setstate(int s, bool r = false) { if (s != 0) clear((int)st | s, r); } Ia_00bae268& find(int i);')
assert 'ar;' in s
s=s.replace('struct Ib_00bae268 {','extern "C" void* fn_00bb3234(__SIZE_TYPE__) @N;\ninline void* operator new(__SIZE_TYPE__ n, const Nt_00bae268&) @N { return fn_00bb3234(n); }\nstruct Ia_00bae268 { Ia_00bae268* nx; int ix; int lo; void* vp; Ia_00bae268(int i, Ia_00bae268* n = 0) : @I { @B} };\nstruct Ib_00bae268 {',1)
s=s.replace('extern "C" void* fn_00bb3234','struct Nt_00bae268 {};\nextern "C" void* fn_00bb3234',1)
I=[('nx(n), ix(i), lo(0), vp(0)',''),('nx(n), ix(i)','lo = 0; vp = 0; ')]
FN=['Ia_00bae268& Ib_00bae268::find(int i) { static Ia_00bae268 sb(0, 0); @D if (i < 0) { setstate(4); return sb; } @L if (q != 0) { q->ix = i; return *q; } ar = new @W Ia_00bae268(i, ar); return *ar; }\n']
L=['for (p = ar, q = 0; p != 0; p = p->nx) if (p->ix == i) return *p; else if (q == 0 && p->lo == 0 && p->vp == 0) q = p;','for (p = ar, q = 0; p != 0; p = p->nx) { if (p->ix == i) return *p; if (q == 0 && p->lo == 0 && p->vp == 0) q = p; }']
J=[]
for n in ('','throw()'):
 for a in I:
  for l in range(2):
   for w in ('(*(Nt_00bae268*)0)',''):
    t=s.replace('@N',n).replace('@I',a[0]).replace('@B',a[1])
    if w=='': t=t.replace('inline void* operator new(__SIZE_TYPE__ n, const Nt_00bae268&)','//')
    J.append((t+FN[0].replace('@D','Ia_00bae268 *p, *q;').replace('@L',L[l]).replace('@W',w),(n,a[1][:2],l,w[:2])))
R=run('00baebcc','_ZN11Ib_00bae2684findEi',J,['-O2']); print([(x[0],J[x[2]][1],x[1] if x[0]>9000 else '') for x in R][:14])
open(S+'/w13.cpp','w').write(J[R[0][2]][0])
