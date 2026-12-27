from rf1 import *
import tryd,re,itertools
s=open(S+'/gm/o3_00b2fad0.cpp').read(); s=s[:s.index('struct Rf {')]
s=s.replace('void rel()','void dst() { g_m.lk(); ck(); fn_00b3227c(this); g_m.ul(); } void ds2() const { g_m.lk(); ((Sb*)this)->ck(); fn_00b3227c((void*)this); g_m.ul(); } void rel()')
F=[]
for t,q in (('Sb* s','P2Sb'),('const Sb* s','PK2Sb'),('volatile Sb* s','PV2Sb'),('void* s','Pv'),('u32 s','j'),('u64 s','y'),('Sb& s','R2Sb'),('const Sb& s','RK2Sb')):
 am='&' if '&' in t else ''
 for c in ('Sb* p = (Sb*)%ss; '%am,'const Sb* p = (const Sb*)%ss; '%am,'Sb* p = (Sb*)(u32)%ss; '%am,'Sb* volatile v = (Sb*)%ss; Sb* p = v; '%am):
  if t=='u64 s' and '(u32)' not in c: continue
  F.append((t,q,c))
V=[];N=[]
for t,q,c in F:
 for b in (('ds2' if 'const Sb* p' in c else 'dst'),):
  V.append(s+'void f(%s) { %s p->%s(); }\n// as ._Z1f%s 00b2f3c0\n'%(t,c,b,q)); N.append((t,c,b))
r=tryd.score('00b2f3c0',V,['-O3']); print([x[0] for x in r])
W=[v.replace('p->dst();','p->rel();').replace('p->ds2();','((Sb*)p)->rel();').replace('00b2f3c0','00b2f4a0') for v in V]
r=tryd.score('00b2f4a0',W,['-O3']); print([x[0] for x in r]); i=min(range(len(V)),key=lambda i:r[i][0]); print(N[i],'; '.join(r[i][1])[:1000])
# free functions / static members / dtor forms
G=['void Sb::X() { g_m.lk(); ck(); fn_00b3227c(this); g_m.ul(); }|._ZN2Sb1XEv','struct D2 { ~D2(); }; D2::~D2() { Sb* s = (Sb*)this; g_m.lk(); s->ck(); fn_00b3227c(s); g_m.ul(); }|._ZN2D2D1Ev','struct Al { void de(Sb* s); }; void Al::de(Sb* s) { }|x']
