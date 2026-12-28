from k3 import *
import os
S=os.environ['S']
print('-----')
fs=[];nm=[]
DAT=['static inline char* dat(B* r) { RefI2* i = (RefI2*)r->e; return *i->a + i->k; }','static inline char* dat(B* r) { RefI2* i = (RefI2*)r->e; char** q = i->a; int k = i->k; return *q + k; }','struct RefI3 { int k; char** a; char* get() const { return *a + k; } };\nstatic inline char* dat(B* r) { return ((RefI3*)r->e)->get(); }']
AD=['vai* n = (vai*)&p->n; ++*n; *n;','vai* n = (vai*)&p->n; ++*n;','addref();']
for d,ad,n,l,t in itertools.product(DAT,AD,(1,2),('u32','int'),range(4)):
    x='#include "wkc2_ref.h"\ntypedef volatile int __attribute__((may_alias)) vai;\nstruct RefI2 { int k; char** a; };\ntypedef RefBlock<%d> B;\n'%n+d+'\nstruct @ : Ref<%d> { @(void* h, const void* s, N n); static int ad(B* p) { vai* n = (vai*)&p->n; return ++*n; } void addref() { ad(p); } char* dd() { return dat(p); } };\nextern "C" { B* fn_00be0f50(void*, N); void fn_00bc4b40(void*, const void*, u32); void zz(void*, N) __asm__(".fn_010566c4"); }\n'.replace('N','%s'%l).replace('Ref<%d>','Ref<%d>'%n)
    x=x.replace('N n',l+' n')
    b='p = fn_00be0f50(h, n); if (p) { %s } '%ad+['char* q = dat(p); fn_00bc4b40(q, s, (n + 15) & ~15); zz(q, n);','char* q = dd(); fn_00bc4b40(q, s, (n + 15) & ~15u); zz(q, n);','fn_00bc4b40(dat(p), s, (n + 15) & ~15); zz(dat(p), n);','void* q = dat(p); u32 m = (n + 15) & ~15; fn_00bc4b40(q, s, m); zz(q, n);'][t]
    fs.append(W+x+'@::@(void* h, const void* s, %s n) { %s }\n'%(l,b)); nm.append((DAT.index(d),AD.index(ad),n,l,t))
fs=[f.replace('@','bufref_00be0fa0') for f in fs]
sy='_ZN15bufref_00be0fa0C1EPvPKv'
import swd
r=None
best=(9999,)
T=bat.target('00be0fa0')
for k,f in enumerate(fs):
    s=sy+('j' if 'N' and nm[k][3]=='u32' else 'i')
    q=compf(s,k,f,['-O2'])
    if q=='x': print(swd.ERR[-1][-400:]); continue
    best=min(best,(bat.sc(T,q[1]),k,len(q[1]),s))
print(best,nm[best[1]]); open(S+'/h_00be0fa0.cpp','w').write(fs[best[1]])
