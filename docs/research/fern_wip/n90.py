from n87 import *
t=['*(void***)%s = %s;','*(void**)%s = (void*)%s;','*(u32*)%s = (u32)%s;']
V=[]
for a in t:
  for b in t:
    for c in t:
      for k in range(5):
        A='struct A : L { ~A() { %s clear(); } };\n'%(a%('this','g_A'))
        if k==0: V.append(A+'struct M : A { ~M() { %s } };\nstruct B : M { ~B() { %s } };\nextern "C" void FN(B* b) { b->B::~B(); _ZdlPv(b); }\n'%(b%('this','g_M'),c%('this','g_B')))
        if k==1: V.append(A+'struct M : A { ~M() { %s } };\nextern "C" void FN(M* b) { %s b->M::~M(); _ZdlPv(b); }\n'%(b%('this','g_M'),c%('b','g_B')))
        if k==2: V.append(A+'extern "C" void FN(A* b) { %s %s b->A::~A(); _ZdlPv(b); }\n'%(c%('b','g_B'),b%('b','g_M')))
        if k==3: V.append(A+'struct M : A { ~M() { %s %s } };\nextern "C" void FN(M* b) { b->M::~M(); _ZdlPv(b); }\n'%(c%('this','g_B'),b%('this','g_M')))
        if k==4: V.append(A+'struct M : A { void d2() { %s this->A::~A(); } };\nextern "C" void FN(M* b) { %s b->d2(); _ZdlPv(b); }\n'%(b%('this','g_M'),c%('b','g_B')))
tryall('00bcf5ec',V,'0137bc18','0137bce8','0137bbd8')
