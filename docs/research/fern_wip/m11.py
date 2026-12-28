from k3 import *
import os
S=os.environ['S']
print('-----')
fs=[]
HF=['struct H { void* p; ~H() { @ } };','struct H { void* p; void clear() { @ } ~H() { clear(); } };','struct H { void* p; void free() { fn_00bc3a10(p); } void clear() { if (p) free(); p = 0; } ~H() { clear(); } };','struct H { void* p; bool ok() const { return p != 0; } void clear() { if (ok()) { fn_00bc3a10(p); p = 0; } } ~H() { clear(); } };','struct H { void* p; bool ok() const { return p != 0; } ~H() { if (ok()) { fn_00bc3a10(p); } p = 0; } };','struct Hb { void* p; ~Hb() { @ } };\nstruct H : Hb { ~H() { } };','struct H { union { void* p; u32 u; }; ~H() { @ } };','struct Hx { ~Hx() { } };\nstruct H : Hx { void* p; ~H() { @ } };']
FR=['if (p) { fn_00bc3a10(p); p = 0; }','if (p) fn_00bc3a10(p); p = 0;','if (!p) return; fn_00bc3a10(p); p = 0;']
MM=['u16 sz; u16 q; char c[80]; H a, b; char d[12]; H e;','u16 sz; u16 q; char c[80]; struct In { H a, b; char d[12]; H e; } in;','u16 sz; u16 q; char c[80]; struct In { H a, b; char d[12]; H e; ~In() { } } in;']
CL=['struct B { virtual void k(); virtual ~B() { } };\nstruct T : B { %s virtual ~T(); };','struct B { virtual void k(); ~B() { } };\nstruct T : B { %s ~T(); };','struct B0 { virtual void k(); virtual ~B0() { } };\nstruct B : B0 { virtual ~B() { } };\nstruct T : B { %s virtual ~T(); };','struct Ex { };\nstruct B : Ex { virtual void k(); virtual ~B() { } };\nstruct T : B { %s virtual ~T(); };','struct B { virtual void k(); virtual ~B() { } };\nstruct T1 : B { %s };\nstruct T : T1 { virtual ~T(); };']
for h in HF:
  for f in (FR if '@' in h else ['']):
    for m in MM:
      for c in CL:
        fs.append('extern "C" void fn_00bc3a10(void*);\n'+h.replace('@',f)+'\n'+c%m+'\nT::~T() { }\n')
for fl in (['-O2'],['-O2','-fno-strict-aliasing'],['-O3','-fno-strict-aliasing']):
    r=go('00bdb3ac',[W+x for x in fs],D=20 if len(fl)==1 else 4,fl=fl,sym='_ZN1TD1Ev',out=S+'/h_00bdb3ac.cpp')
    i=r[1]; print(fs[i])
