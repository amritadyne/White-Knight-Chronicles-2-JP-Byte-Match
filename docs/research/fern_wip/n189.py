import os,sys,itertools; sys.path.insert(0,os.environ['S'])
from kp import *
a='00d15d30'; x=open(S+'/clm_%s.cpp'%a).read(); J=[]
i=x.index('static inline void go_%s('%a); H=x[:i]
A=lambda s:s.replace('X',a)
F1=['for (Rs_X* r = c->fr(0, 0); r; r = c->fr(0, r)) stub_00d156d8(r, &a);','Rs_X* r = 0; while ((r = c->fr(0, r)) != 0) stub_00d156d8(r, &a);','for (Rs_X* r = 0; (r = c->fr(0, r)); ) stub_00d156d8(r, &a);','Rs_X* r = 0; while (1) { r = c->fr(0, r); if (!r) break; stub_00d156d8(r, &a); }','do { } while (0); for (Rs_X* r = c->fr(0, 0); r; r = c->fr(0, r)) stub_00d156d8(r, &a);']
F2=['for (Ot_X* k = c->nc(0, 0, 0); k; k = c->nc(0, 0, k)) { a.pushBack(k); }','for (Ot_X* k = c->nc(0, 0, 0); k; k = c->nc(0, 0, k)) { if (a.m_size == (a.m_capacityAndFlags & 0x3fffffff)) fn_00c86620(&a, 4); a.m_data[a.m_size++] = k; }','Ot_X* k = 0; while ((k = c->nc(0, 0, k)) != 0) { if (a.m_size == (a.m_capacityAndFlags & 0x3fffffff)) fn_00c86620(&a, 4); a.m_data[a.m_size++] = k; }']
for f1 in F1:
 for f2 in F2:
  for w in (0,1,2):
   bd='hkArray_X<Ot_X*> a; %s %s for (int i = 0; i < a.m_size; i++) { Ot_X* o = a[i]; char b[24]; m.ins(o->nm(b), o); }'%(f1,f2)
   if w==1: # helper for collecting
    y=A('static inline void ca_X(Ct_X* c, hkArray_X<Ot_X*>& a) { %s %s }\nRg_X::Rg_X(Ct_X* c) { hkArray_X<Ot_X*> a; ca_X(c, a); for (int i = 0; i < a.m_size; i++) { Ot_X* o = a[i]; char b[24]; m.ins(o->nm(b), o); } }\n'%(f1,f2))
   elif w==2: y=A('static inline void ca_X(Ct_X* c, hkArray_X<Ot_X*>* q) { hkArray_X<Ot_X*>& a = *q; %s %s }\nRg_X::Rg_X(Ct_X* c) { hkArray_X<Ot_X*> a; ca_X(c, &a); for (int i = 0; i < a.m_size; i++) { Ot_X* o = a[i]; char b[24]; m.ins(o->nm(b), o); } }\n'%(f1,f2))
   else: y=A('Rg_X::Rg_X(Ct_X* c) { %s }\n'%bd)
   J.append((H+y,(F1.index(f1),F2.index(f2),w)))
sy='_ZN11Rg_%sC1EP11Ct_%s'%(a,a); R=run(a,sy,J,HF); keep(a,sy,'hk3',R,J); print([(r[0],J[r[2]][1]) for r in R][:20])
