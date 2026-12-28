from n87 import *
sed=None
V=[]
for t1 in ('*(void***)b = %s;','*(void**)b = (void*)%s;','*(u32*)b = (u32)%s;'):
  for t2 in ('*(void***)b = %s;','*(void**)b = (void*)%s;','*(u32*)b = (u32)%s;'):
    V+=['extern "C" void FN(L* b) { void** v = g_A; %s %s b->clear(); }\n'%(t1%'g_M',t2%'v'),
    'static inline void dd(L* b, void** v) { %s b->clear(); }\nextern "C" void FN(L* b) { %s dd(b, g_A); }\n'%(t2%'v',t1%'g_M'),
    'struct A : L { void d(void** v) { L* b = this; %s clear(); } };\nextern "C" void FN(A* b) { %s b->d(g_A); }\n'%(t2%'v',t1%'g_M'),
    'struct A : L { ~A() { L* b = this; %s clear(); } };\nextern "C" void FN(A* b) { void** v = g_A; %s b->A::~A(); }\n'%(t2%'g_A',t1%'g_M'),
    'struct A : L { void d() { L* b = this; %s clear(); } };\nextern "C" void FN(A* b) { %s b->d(); }\n'%(t2%'g_A',t1%'g_M'),
    'struct A : L { void d() { L* b = this; %s clear(); } };\nstruct M : A { void d2() { A* b = this; %s d(); } };\nstruct Bz : M { void e() { d2(); } };\nextern "C" void FN(Bz* b) { b->e(); }\n'%(t2%'g_A',t1%'g_M'),
    'struct A : L { ~A() { L* b = this; %s clear(); } };\nstruct M : A { void d2() { A* b = this; %s b->A::~A(); } };\nextern "C" void FN(M* b) { b->d2(); }\n'%(t2%'g_A',t1%'g_M'),
    'struct A : L { ~A() { L* b = this; %s b->clear(); } };\nstruct M : L { ~M() { A* b = (A*)this; %s b->A::~A(); } };\nextern "C" void FN(M* b) { b->M::~M(); }\n'%(t2%'g_A',t1%'g_M')]
for a,A,M in (('00bcfa14','0137bc08','0137bbe8'),('00bcf4b4','0137bc18','0137bbc8'),('00bcf220','0137bc28','0137bbe0')): tryall(a,V,A,M)
tys=['*(void***)this = %s;','*(void**)this = (void*)%s;','*(u32*)this = (u32)%s;']
W5=['struct A : L { ~A() { *(void***)this = g_A; clear(); } };\nstruct M : A { ~M() { %s } };\nextern "C" void FN(M* b) { %s b->M::~M(); _ZdlPv(b); }\n'%(tys[c]%'g_M',tys[a].replace('this','b')%'g_B') for a in range(3) for c in range(3)]
W5+=['struct A : L { ~A() { *(void***)this = g_A; clear(); } };\nextern "C" void FN(A* b) { %s %s b->A::~A(); _ZdlPv(b); }\n'%(tys[a].replace('this','b')%'g_B',tys[c].replace('this','b')%'g_M') for a in range(3) for c in range(3)]
W5+=['struct A : L { ~A() { *(void***)this = g_A; clear(); } };\nstruct M : A { ~M() { %s } };\nstruct B : M { ~B() { %s } };\nextern "C" void FN(B* b) { b->B::~B(); _ZdlPv(b); }\n'%(tys[c]%'g_M',tys[a]%'g_B') for a in range(3) for c in range(3)]
tryall('00bcf5ec',W5,'0137bc18','0137bce8','0137bbd8')
