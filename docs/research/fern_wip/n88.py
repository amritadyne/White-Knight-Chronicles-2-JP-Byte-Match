from n87 import *
tys=['*(void***)this = %s;','*(void**)this = (void*)%s;','*(u32*)this = (u32)%s;','*(void* volatile*)this = (void*)%s;','*(char**)this = (char*)%s;']
V=[]
for a in range(5):
  for b in range(5):
    m,c=tys[a]%'g_M',tys[b]%'g_A'
    V+=['struct M : L { ~M() { %s { %s clear(); } } };\nextern "C" void FN(M* b) { b->M::~M(); }\n'%(m,c),
     'struct A : L { void d() { %s clear(); } };\nextern "C" void FN(A* b) { %s b->d(); }\n'%(c,m.replace('this','b')),
     'struct A : L { ~A() { %s clear(); } };\nstruct M : A { ~M() { %s } };\nextern "C" void FN(M* b) { b->M::~M(); }\n'%(c,m),
     'struct A : L { ~A() { %s clear(); } };\nextern "C" void FN(A* b) { %s b->A::~A(); }\n'%(c,m.replace('this','b'))]
for a,A,M in (('00bcfa14','0137bc08','0137bbe8'),('00bcf4b4','0137bc18','0137bbc8'),('00bcf220','0137bc28','0137bbe0')): tryall(a,V,A,M)
W5=['struct A : L { ~A() { *(void***)this = g_A; clear(); } };\nextern "C" void FN(A* b) { %s %s b->A::~A(); _ZdlPv(b); }\n'%(tys[a].replace('this','b')%'g_B',tys[c].replace('this','b')%'g_M') for a in range(5) for c in range(5)]
W5+=['struct A : L { ~A() { *(void***)this = g_A; clear(); } };\nstruct M : A { ~M() { %s } };\nextern "C" void FN(M* b) { %s b->M::~M(); _ZdlPv(b); }\n'%(tys[c]%'g_M',tys[a].replace('this','b')%'g_B') for a in range(5) for c in range(5)]
tryall('00bcf5ec',W5,'0137bc18','0137bbd8','0137bce8')
