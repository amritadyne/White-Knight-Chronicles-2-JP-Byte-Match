from hv1 import *; import itertools
s=open(S+'/hp/ju8.cpp').read(); init('00d8b37c',s)
E='{ hkV &u = o[0], &v = o[1]; u.q = vec_min(z[0].q, z[1].q); v.q = vec_max(vec_sld(z[0].q, z[0].q, 0), z[1].q); u.q = vec_sub(u.q, k); v.q = vec_add(v.q, k); }'; assert E in s
H='''static inline void mi(hkV& o, const hkV& a, const hkV& b) { o.q = vec_min(a.q, b.q); } static inline void ma(hkV& o, const hkV& a, const hkV& b) { o.q = vec_max(a.q, b.q); }
static inline void su(hkV& o, const hkV& a, V4 b) { o.q = vec_sub(a.q, b); } static inline void ad(hkV& o, const hkV& a, V4 b) { o.q = vec_add(a.q, b); }
'''
MM=['hkV a, b; mi(a, z[0], z[1]); hkV y; y.q = vec_sld(z[0].q, z[0].q, 0); ma(b, y, z[1]);','hkV a = z[0]; hkV b; b.q = vec_sld(a.q, a.q, 0); mi(a, a, z[1]); ma(b, b, z[1]);','hkV a = z[0]; hkV b; b.q = vec_sld(a.q, a.q, 0); for (int i = 1; i < 2; i++) { mi(a, a, z[i]); ma(b, b, z[i]); }','hkV a, b; { const hkV &c = z[0], &d = z[1]; a.q = c.q; b.q = vec_sld(c.q, c.q, 0); mi(a, a, d); ma(b, b, d); }','hkV a, b; { const hkV &c = z[0], &d = z[1]; mi(a, c, d); b.q = vec_max(vec_sld(c.q, c.q, 0), d.q); }','hkV a, b; { const hkV* c = z; const hkV* const e = z + 2; a.q = c->q; b.q = vec_sld(c->q, c->q, 0); for (++c; c < e; ++c) { mi(a, a, *c); ma(b, b, *c); } }',
'hkV a, b; { hkV* c = z; b.q = a.q = c->q; b.q = vec_sld(b.q, b.q, 0); c++; mi(a, a, *c); ma(b, b, *c); }']
ST=['su(o[0], a, k); ad(o[1], b, k);','hkV &u = o[0], &v = o[1]; su(u, a, k); ad(v, b, k);','o[1] = b; su(o[0], a, k); ad(o[1], b, k);','hkV &u = o[0], &v = o[1]; u = a; v = b; su(u, a, k); ad(v, b, k);','su(a, a, k); ad(b, b, k); o[0] = a; o[1] = b;','su(a, a, k); ad(b, b, k); hkV& v = o[1]; v = b; o[0] = a; v = b;','hkV& v = o[1]; v = b; su(o[0], a, k); ad(v, b, k);','hkV& v = o[1]; v = a; su(o[0], a, k); ad(v, b, k);','hkV& v = o[1]; su(o[0], a, k); v = b; ad(v, b, k);','hkV& v = o[1]; o[0] = a; su(o[0], a, k); ad(v, b, k); v = v;']
i=s.index('static inline void tr2(')
J=[(s[:i]+H+s[i:].replace(E,m+' '+t),(a,b)) for (a,m),(b,t) in itertools.product(enumerate(MM),enumerate(ST))]
ev(J,out='hp/jv1',top=5); raw(open(S+'/hp/jv1.cpp').read(),n=0,m=60)
