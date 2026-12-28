from hv1 import *; import itertools
s=open(S+'/hp/ju8.cpp').read(); init('00d8b37c',s)
E='{ hkV &u = o[0], &v = o[1]; u.q = vec_min(z[0].q, z[1].q); v.q = vec_max(vec_sld(z[0].q, z[0].q, 0), z[1].q); u.q = vec_sub(u.q, k); v.q = vec_add(v.q, k); }'; assert E in s
H='''typedef vector unsigned int U4; static inline void mi(hkV& o, const hkV& a, const hkV& b) { o.q = vec_min(a.q, b.q); } static inline void ma(hkV& o, const hkV& a, const hkV& b) { o.q = vec_max(a.q, b.q); }
'''
MM=['V4 a = z[0].q, b = a; a = vec_min(a, z[1].q); b = vec_max(b, z[1].q);','V4 a = z[0].q, b = z[0].q; for (int i = 1; i < 2; i++) { a = vec_min(a, z[i].q); b = vec_max(b, z[i].q); }','V4 a = vec_min(z[0].q, z[1].q); V4 b = vec_max(z[0].q, z[1].q);','hkV A_, B_; A_ = B_ = z[0]; for (int i = 1; i < 2; i++) { mi(A_, A_, z[i]); ma(B_, B_, z[i]); } V4 a = A_.q, b = B_.q;','V4 a = (V4)*(U4*)&z[0], b = z[0].q; a = vec_min(a, z[1].q); b = vec_max(b, z[1].q);','V4 b = (V4)*(U4*)&z[0], a = z[0].q; a = vec_min(a, z[1].q); b = vec_max(b, z[1].q);','V4 a = (V4)*(U4*)&z[0], b = a; a = vec_min(a, z[1].q); b = vec_max(b, z[1].q);','V4 a = (V4)*(U4*)&z[0], b = a; for (int i = 1; i < 2; i++) { a = vec_min(a, z[i].q); b = vec_max(b, z[i].q); }','V4 a, b; { union { V4 q; float f[4]; } w; w.q = z[0].q; a = w.q; b = w.q; } a = vec_min(a, z[1].q); b = vec_max(b, z[1].q);']
ST=['hkV& v = o[1]; o[0].q = vec_sub(a, k); v.q = b; v.q = vec_add(b, k);','hkV& v = o[1]; v.q = b; o[0].q = vec_sub(a, k); v.q = vec_add(b, k);','o[0].q = vec_sub(a, k); o[1].q = vec_add(b, k);','hkV &u = o[0], &v = o[1]; u.q = a; v.q = b; u.q = vec_sub(u.q, k); v.q = vec_add(v.q, k);']
i=s.index('static inline void tr2(')
J=[(s[:i]+H+s[i:].replace(E,m+' '+t),(a,b)) for (a,m),(b,t) in itertools.product(enumerate(MM),enumerate(ST))]
ev(J,out='hp/jv4',top=9); raw(open(S+'/hp/jv4.cpp').read(),n=0,m=60)
