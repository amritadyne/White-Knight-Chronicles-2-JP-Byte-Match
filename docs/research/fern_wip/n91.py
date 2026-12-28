from n87 import *
t=['*(void***)%s = %s;','*(void**)%s = (void*)%s;','*(u32*)%s = (u32)%s;']
V=[]
for a in t[:2]:
  for b in t:
    for c in t:
        d='struct A : L { void d() { %s clear(); } void dv(void** v) { %s clear(); } };\n'%(a%('this','g_A'),a%('this','v'))
        for call in ('b->d();','b->dv(g_A);'):
          V.append(d+'extern "C" void FN(A* b) { %s %s %s _ZdlPv(b); }\n'%(c%('b','g_B'),b%('b','g_M'),call))
          V.append(d+'struct M : A { void e() { M* b = this; %s %s } };\nextern "C" void FN(M* b) { %s b->e(); _ZdlPv(b); }\n'%(b%('b','g_M'),call,c%('b','g_B')))
          V.append(d+'struct M : A { ~M() { M* b = this; %s %s } };\nextern "C" void FN(M* b) { %s b->M::~M(); _ZdlPv(b); }\n'%(b%('b','g_M'),call,c%('b','g_B')))
          V.append(d+'struct M : A { ~M() { M* b = this; %s %s %s } };\nextern "C" void FN(M* b) { b->M::~M(); _ZdlPv(b); }\n'%(c%('b','g_B'),b%('b','g_M'),call))
          V.append(d+'struct M : A { ~M() { M* b = this; %s %s } };\nstruct B : M { ~B() { B* b = this; %s } };\nextern "C" void FN(B* b) { b->B::~B(); _ZdlPv(b); }\n'%(b%('b','g_M'),call,c%('b','g_B')))
        A='struct A : L { ~A() { %s clear(); } };\n'%(a%('this','g_A'))
        V.append(A+'struct M : A { void e() { M* b = this; %s } ~M() { M* b = this; %s } };\nextern "C" void FN(M* b) { b->e(); b->M::~M(); _ZdlPv(b); }\n'%(c%('b','g_B'),b%('b','g_M')))
        V.append(A+'struct M : A { ~M() { M* b = this; %s } };\nstruct B : M { ~B() { B* b = this; %s } };\nextern "C" void FN(B* q) { M* b = q; %s b->M::~M(); _ZdlPv(b); }\n'%(b%('b','g_M'),c%('b','g_B'),c%('b','g_B')))
tryall('00bcf5ec',V,'0137bc18','0137bce8','0137bbd8')
