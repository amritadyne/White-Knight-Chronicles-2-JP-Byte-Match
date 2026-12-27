from rp1 import *
import re
s=open(S+'/u2/last_00b69908.cpp').read(); V=[]
M='Nn* me(const Ky* q) { return eq(&k, q) ? this : 0; }'; assert M in s
F='Nn* f(Tt* t, const Ky* k) { Nn* r = t->me(k);'; assert F in s
ms=[M,'Nn* me(const Ky* q) { if (eq(&k, q)) return this; return 0; }','Nn* me(const Ky& q) { return eq(&k, &q) ? this : 0; }','bool is(const Ky* q) const { return eq(&k, q); } Nn* me(const Ky* q) { return is(q) ? this : 0; }','bool is(const Ky& q) const { return eq(&k, &q); } Nn* me(const Ky& q) { return is(q) ? this : 0; }','Nn* me(const Ky* q) { const Ky* z = &k; return eq(z, q) ? this : 0; }']
for m in ms:
 for g in (F,'Nn* f(Tt* t, const Ky* k) { Nn* w = t; Nn* r = w->me(k);','Nn* f(Tt* t, volatile Ky* k_c) { const Ky* k = (const Ky*)k_c; Nn* r = t->me(k);','Nn* f(volatile Tt* t_c, const Ky* k) { Tt* t = (Tt*)t_c; Nn* r = t->me(k);','Nn* f(Tt* t, const Ky* k) { Nn* r; { Nn* w = t; r = eq(&w->k, k) ? w : 0; }','Nn* f(Tt* t, const Ky* k) { Nn* r = t; r = eq(&r->k, k) ? r : 0;'):
  v=s.replace(M,m).replace(F,g)
  if 'Ky& q' in m: v=v.replace('me(k)','me(*k)')
  if 'volatile Ky' in g: v=v.replace('PK2Ky','PV2Ky')
  if 'volatile Tt' in g: v=v.replace('P2TtPK','PV2TtPK')
  V.append(v)
go('00b69908',V)
