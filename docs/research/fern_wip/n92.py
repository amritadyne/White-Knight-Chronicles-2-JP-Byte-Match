from n87 import *
t=['*(void***)%s = %s;','*(void**)%s = (void*)%s;','*(u32*)%s = (u32)%s;']
V=[]
HA=['{ u32 h = (u32)this; %s clear(); }','{ unsigned long long h = (u32)this; %s clear(); }','{ u32 h = (u32)this; %s ((L*)h)->clear(); }','{ L* h = this; %s h->clear(); }','{ L* h = this; %s clear(); }','{ OListBase* h = this; %s clear(); }','{ void* h = this; %s clear(); }']
for ha in HA:
 for a in t:
  for b in t[:2]:
   for c in t[:2]:
     for dt in (0,1):
      ab=ha%(a%('(u32)h' if 'long' in ha else 'h','g_A'))
      A='struct A : L { ~A() %s };\n'%ab if dt==0 else 'struct A : L { void d() %s };\n'%ab
      ca='' if dt==0 else 'this->d();'
      V.append(A+'struct M : A { ~M() { %s %s } };\nextern "C" void FN(M* b) { %s b->M::~M(); _ZdlPv(b); }\n'%(b%('this','g_M'),ca,c%('b','g_B')))
      V.append(A+'struct M : A { ~M() { %s %s } };\nstruct B : M { ~B() { %s } };\nextern "C" void FN(B* b) { b->B::~B(); _ZdlPv(b); }\n'%(b%('this','g_M'),ca,c%('this','g_B')))
      V.append(A+'extern "C" void FN(A* b) { %s %s %s _ZdlPv(b); }\n'%(c%('b','g_B'),b%('b','g_M'),'b->A::~A();' if dt==0 else 'b->d();'))
print(len(V)); tryall('00bcf5ec',V,'0137bc18','0137bce8','0137bbd8')
