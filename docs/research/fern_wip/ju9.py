from hv1 import *; import itertools
s=open(S+'/hp/ju8.cpp').read(); init('00d8b37c',s)
E='{ hkV &u = o[0], &v = o[1]; u.q = vec_min(z[0].q, z[1].q); v.q = vec_max(vec_sld(z[0].q, z[0].q, 0), z[1].q); u.q = vec_sub(u.q, k); v.q = vec_add(v.q, k); }'; assert E in s
MM=['const V4 a = vec_min(z[0].q, z[1].q), b = vec_max(vec_sld(z[0].q, z[0].q, 0), z[1].q);','const V4 y = vec_sld(z[0].q, z[0].q, 0); const V4 a = vec_min(z[0].q, z[1].q), b = vec_max(y, z[1].q);','V4 a = z[0].q; V4 b = vec_sld(a, a, 0); a = vec_min(a, z[1].q); b = vec_max(b, z[1].q);','V4 a = z[0].q; V4 b = vec_sld(a, a, 0); for (int i = 1; i < 2; i++) { a = vec_min(a, z[i].q); b = vec_max(b, z[i].q); }','V4 a, b; { const V4 y = z[1].q; const V4 x = z[0].q; b = vec_sld(x, x, 0); a = vec_min(x, y); b = vec_max(b, y); }']
ST=['o[0].q = vec_sub(a, k); o[1].q = vec_add(b, k);','hkV& v = o[1]; o[0].q = vec_sub(a, k); v.q = vec_add(b, k);','mm(o[0], o[1], vec_sub(a, k), vec_add(b, k));','const V4 c = vec_sub(a, k), d = vec_add(b, k); o[0].q = c; o[1].q = d;','hkV* w = o + 1; o[0].q = vec_sub(a, k); w->q = vec_add(b, k);','o->q = vec_sub(a, k); o++; o->q = vec_add(b, k);','V4* w = (V4*)o; *w++ = vec_sub(a, k); *w = vec_add(b, k);','reinterpret_cast<AB2*>(o)->set(vec_sub(a, k), vec_add(b, k));','reinterpret_cast<AB2*>(o)->ex(a, b, k);','((AB2*)o)->s0(a, b); ((AB2*)o)->ex2(k);','{ hkV &v = o[1]; v.q = b; o[0].q = vec_sub(a, k); v.q = vec_add(b, k); }','{ hkV &v = o[1], &u = o[0]; hkV c, d; c.q = a; d.q = b; u.q = vec_sub(c.q, k); v.q = vec_add(d.q, k); }']
H='''struct AB2 { hkV m, x; void set(V4 a, V4 b) { m.q = a; x.q = b; } void ex(V4 a, V4 b, V4 k) { hkV& u = m; hkV& v = x; u.q = vec_sub(a, k); v.q = vec_add(b, k); } void s0(V4 a, V4 b) { m.q = a; x.q = b; } void ex2(V4 k) { hkV& v = x; m.q = vec_sub(m.q, k); v.q = vec_add(v.q, k); } };
static inline void mm(hkV& a, hkV& b, V4 c, V4 d) { a.q = c; b.q = d; }
'''
i=s.index('static inline void tr2(')
J=[(s[:i]+H+s[i:].replace(E,m+' '+t),(a,b)) for (a,m),(b,t) in itertools.product(enumerate(MM),enumerate(ST))]
ev(J,out='hp/ju9',top=5); raw(open(S+'/hp/ju9.cpp').read(),n=0,m=60)
