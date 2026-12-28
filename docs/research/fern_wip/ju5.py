from hv1 import *; import itertools
s=open(S+'/hp/ju4b.cpp').read(); init('00d8b37c',s)
C0='const hkV& col(int i) const { return (&a)[i]; }'; assert C0 in s
CO=[C0,'const hkV& col(int i) const { return ((const hkV*)this)[i]; }','const hkV& col(int i) const { return *(const hkV*)((const float*)this + 4 * i); }','const hkV& col(int i) const { const hkV* p = &a; return p[i]; }','const hkV& col(int i) const { return const_cast<Tr*>(this)->cc(i); } hkV& cc(int i) { return (&a)[i]; }','const hkV& col(int i) const { return *(&a + i); }','const hkV& col(int i) const { const long k = i; return (&a)[k]; }']
i=s.index('static inline void tp('); e=s.index('\n',i); print(s[i:e]); 
T0=s[i:e]
B=['V4 x = t.col(3).q; x = vec_madd(vec_splat(p.q, 0), t.col(0).q, x); x = vec_madd(vec_splat(p.q, 1), t.col(1).q, x); x = vec_madd(vec_splat(p.q, 2), t.col(2).q, x); o.q = x;',
'const hkV* c = &t.a; V4 x = c[3].q; x = vec_madd(vec_splat(p.q, 0), c->q, x); c++; x = vec_madd(vec_splat(p.q, 1), c->q, x); c++; x = vec_madd(vec_splat(p.q, 2), c->q, x); o.q = x;',
'V4 x = t.col(3).q; for (int i = 0; i < 3; i++) { const V4 c = t.col(i).q; x = i == 0 ? vec_madd(vec_splat(p.q, 0), c, x) : i == 1 ? vec_madd(vec_splat(p.q, 1), c, x) : vec_madd(vec_splat(p.q, 2), c, x); } o.q = x;',
'V4 x = t.col(3).q; for (int i = 0; i < 3; i++) { V4 k; switch (i) { case 0: k = vec_splat(p.q, 0); break; case 1: k = vec_splat(p.q, 1); break; default: k = vec_splat(p.q, 2); } x = vec_madd(k, t.col(i).q, x); } o.q = x;',
'const hkV &a = t.col(0), &b = t.col(1), &c = t.col(2), &d = t.col(3); o.q = vec_madd(vec_splat(p.q, 2), c.q, vec_madd(vec_splat(p.q, 1), b.q, vec_madd(vec_splat(p.q, 0), a.q, d.q)));']
E0='o[0].q = vec_sub(vec_min(z[0].q, z[1].q), k); o[1].q = vec_add(vec_max(vec_sld(z[0].q, z[0].q, 0), z[1].q), k);'; assert E0 in s
E=[E0,'V4 m = z[0].q; V4 x = vec_sld(m, m, 0); for (int i = 1; i < 2; i++) { m = vec_min(m, z[i].q); x = vec_max(x, z[i].q); } o[0].q = vec_sub(m, k); o[1].q = vec_add(x, k);','V4 m = z[0].q; V4 x = vec_sld(m, m, 0); for (int i = 0; i < 2; i++) { m = vec_min(m, z[i].q); x = vec_max(x, z[i].q); } o[0].q = vec_sub(m, k); o[1].q = vec_add(x, k);']
J=[]
for (a,c),(b,x),(d,q) in itertools.product(enumerate(CO),enumerate(B),enumerate(E)):
  J.append((s.replace(C0,c).replace(T0,'static inline void tp(hkV& o, const Tr& t, const hkV& p) { '+x+' }').replace(E0,q),(a,b,d)))
ev(J,out='hp/ju5',top=8); raw(open(S+'/hp/ju5.cpp').read(),n=0,m=50)
