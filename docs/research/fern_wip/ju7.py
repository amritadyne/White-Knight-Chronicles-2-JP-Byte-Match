from hv1 import *; import itertools
s=open(S+'/hp/ju6.cpp').read(); init('00d8b37c',s)
i=s.index('const Tr t(t0);'); assert s.count('const Tr t(t0);')==1
P=['Tr t; { const V4 a = t0.a.q, b = t0.b.q, c = t0.c.q, d = t0.d.q; REF r0.q = a; r1.q = b; r2.q = c; r3.q = d; }',
'Tr t; { REF const V4 a = t0.a.q, b = t0.b.q, c = t0.c.q, d = t0.d.q; r0.q = a; r1.q = b; r2.q = c; r3.q = d; }',
'Tr t; REF { const V4 a = t0.a.q, b = t0.b.q, c = t0.c.q, d = t0.d.q; r0.q = a; r1.q = b; r2.q = c; r3.q = d; }',
'Tr t; { const V4 a = t0.col(0).q, b = t0.col(1).q, c = t0.col(2).q, d = t0.col(3).q; REF r0.q = a; r1.q = b; r2.q = c; r3.q = d; }','Tr t; { const V4 b = t0.b.q, c = t0.c.q, d = t0.d.q, a = t0.a.q; REF r0.q = a; r1.q = b; r2.q = c; r3.q = d; }','Tr t; for (int i = 0; i < 4; i++) (&t.a)[i] = t0.col(i);']
R=['hkV &r0 = t.a, &r1 = (&t.a)[1], &r2 = (&t.a)[2], &r3 = (&t.a)[3];','hkV* const h = &t.a; hkV &r0 = h[0], &r1 = h[1], &r2 = h[2], &r3 = h[3];']
D0='const hkV &a = t.col(0), &b = t.col(1), &c = t.col(2), &d = t.col(3);'; assert D0 in s
E0='o[0].q = vec_sub(vec_min(z[0].q, z[1].q), k); o[1].q = vec_add(vec_max(vec_sld(z[0].q, z[0].q, 0), z[1].q), k);'; assert E0 in s
E=[E0,'st(o[0], vec_sub(vec_min(z[0].q, z[1].q), k)); st(o[1], vec_add(vec_max(vec_sld(z[0].q, z[0].q, 0), z[1].q), k));','{ hkV &u = o[0], &v = o[1]; u.q = vec_min(z[0].q, z[1].q); v.q = vec_max(vec_sld(z[0].q, z[0].q, 0), z[1].q); u.q = vec_sub(u.q, k); v.q = vec_add(v.q, k); }']
D=[D0]+['const hkV &a = r0, &b = r1, &c = r2, &d = r3;','const hkV &a = t.a, &b = r1, &c = r2, &d = r3;']
J=[]
for (a,p),(b,r),(c,d),(x,q) in itertools.product(enumerate(P),enumerate(R),enumerate(D),enumerate(E)):
  if c and a!=2: continue
  J.append((s.replace('const Tr t(t0);',p.replace('REF',r)).replace(D0,d).replace(E0,q).replace('static inline void tp(','static inline void st(hkV& a, V4 b) { a.q = b; }\nstatic inline void tp('),(a,b,c,x)))
ev(J,out='hp/ju7',top=8); raw(open(S+'/hp/ju7.cpp').read(),n=0,m=70)
