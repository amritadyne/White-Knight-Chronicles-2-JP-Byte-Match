import j2; from j2 import *
o=dict(F); F.clear()
# gv reloaded: nothing hoisted across; the vtable stores use separate addresses
def alt(s):
    yield 'c',s.replace('T() : a(0) {}','T() { a = 0; }')
    for k in (1,2):
        pass
SB=[('00b5a74c','._Z1fPvS_S_iPKh'),('00b5ac68','._Z1fPvP2Rxi'),('00b5a87c','._Z1fPvS_S_PKcPKh')]
def bases(s):
    yield '',s
    yield 'C',s.replace('T() : a(0) {}','T() { a = 0; }')
    yield 'n',s.replace('extern void* gv;','extern void* gv; ').replace('fn_00b7e84c(gv,','fn_00b7e84c(*(void* volatile*)&gv,')
    # one more empty level
    yield 'L',s.replace('struct T : LB {','struct LD : LB { virtual ~LD() {} };\nstruct T : LD {').replace('struct T : L1 {','struct LD : L1 { virtual ~LD() {} };\nstruct T : LD {')
    yield 'D',s.replace('struct L1 : stub_C { int z; virtual ~L1() {} };','struct L1 : stub_C { int z; };').replace('struct T : L1 {','struct LD : L1 { virtual ~LD() {} };\nstruct T : LD {')
    yield 'E',s.replace('virtual ~T(); };','virtual ~T() { stub_any(); } };')
    g='struct Gv { void* p; };\nextern "C" Gv* gvp;\n'
    yield 'P',s.replace('extern void* gv;','struct Gv { void* p; }; extern Gv gvs;').replace('(gv,','(gvs.p,')
    yield 'Q',s.replace('extern void* gv;','struct Gv { void* p; }; extern Gv* gvs;').replace('(gv,','(gvs->p,')
for x,sy in SB:
    for l,s in o[x]:
        for k,t in bases(s): F.setdefault(x,[]).append((l+k,t))
    if x=='00b5ac68':
        for l,s in list(F[x]):
            for a,b in ((43667,43748),):
                t=s.replace('u32 v = 43748; if (k == 25) v = 43667; fn_00b84d78(t->a, v & 43767);','fl(t->a, k == 25 ? 43667 : 43748, 43767);').replace('T* f(void*, Rx','static __attribute__((always_inline)) void fl(void* p, u32 v, u32 m) { u32 x = v; x &= m; fn_00b84d78(p, x); }\nT* f(void*, Rx')
                if t!=s: F[x].append((l+'f',t))
import re
F.clear()
from j2 import NW
o2=o
D8='struct D { int z[7]; %s D(const Op& o, void* x) { fn_00afe49c(this, o, x); } };\n'%NW
for k,b in enumerate(('Op r(fn_00af73a0(t, Op(o))); return new D(Op(r), x);','Rx* r = fn_00af73a0(t, Op(o)); return new D(Op(r), x);','Op r(fn_00af73a0(t, Op(o))); return new D(r, x);','Op r = fn_00af73a0(t, Op(o)); Op q = r; D* d = new D(q, x); return d;')):
    F.setdefault('00af7824',[]).append((str(k),W+PF+nt('Rx*','fn_00af73a0','void*, const Op&')+'extern "C" void fn_00afe49c(void*, const Op&, void*);\n'+D8+'D* f(void* t, const Op& o, void* x) { '+b+' }\n// as ._Z1fPvRK2OpS_ 00af7824\n'))
for x,sy in SB[:1]:
    for l,s in o[x][:1]:
        for i,e in enumerate(('K2 q; if (k == 1) q = k2b; else if (k == 2) q = k2a; else q = k2c;','K2 q = k2b; if (k != 1) q = k == 2 ? k2a : k2c;','K2 q; switch (k) { case 1: q = k2b; break; case 2: q = k2a; break; default: q = k2c; }')):
            for j,b in enumerate(('T* t = new T; u8 m = 0; if (s) m = s[3]; %s fn_00b7e84c(gv, &t->a, y, y, q, m);','T* t = new T; u8 m = s ? s[3] : 0; %s fn_00b7e84c(gv, &t->a, y, y, q, m);','T* t = new T; %s fn_00b7e84c(gv, &t->a, y, y, q, s ? s[3] : 0);')):
                t=re.sub(r'T\* t = new T;.*?(?= fn_00b76c14\()',lambda m:b%e,s)
                t=t.replace('struct T : L1 {','struct LD : L1 { virtual ~LD() {} };\nstruct T : LD {')
                F.setdefault(x,[]).append(('%d%d'%(i,j),t))
                F[x].append(('%d%dI'%(i,j),t.replace(e,'K2 q = kk(k);').replace('T* f(void*','static inline K2 kk(int k) { %s return q; }\nT* f(void*'%e)))
if __name__=='__main__': main()
