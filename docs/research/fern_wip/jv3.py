from hv1 import *; import itertools
s=open(S+'/hp/ju8.cpp').read(); init('00d8b37c',s)
E='{ hkV &u = o[0], &v = o[1]; u.q = vec_min(z[0].q, z[1].q); v.q = vec_max(vec_sld(z[0].q, z[0].q, 0), z[1].q); u.q = vec_sub(u.q, k); v.q = vec_add(v.q, k); }'; assert E in s
MM=['V4 a = z[1].q, b = a; for (int i = 0; i < 1; i++) { a = vec_min(z[i].q, a); b = vec_max(vec_sld(z[i].q, z[i].q, 0), b); }',
'V4 a = z[1].q, b = a; for (int i = 0; i >= 0; i--) { a = vec_min(z[i].q, a); b = vec_max(vec_sld(z[i].q, z[i].q, 0), b); }',
'V4 a = z[1].q, b = a; for (int i = 0; i < 1; i++) { const V4 c = z[i].q; a = vec_min(c, a); b = vec_max(vec_sld(c, c, 0), b); }',
'V4 a, b; { int j = 0; a = z[j].q; b = vec_sld(a, a, 0); for (int i = 1; i < 2; i++) { a = vec_min(a, z[i].q); b = vec_max(b, z[i].q); } }',
'V4 a, b; for (int i = 0; i < 2; i++) { const V4 c = z[i].q; if (i == 0) { a = c; b = vec_sld(c, c, 0); } else { a = vec_min(a, c); b = vec_max(b, c); } }',
'V4 a = z[0].q, b = vec_sld(a, a, 0); const hkV* c = z; for (int i = 1; i < 2; i++) { c++; a = vec_min(a, c->q); b = vec_max(b, c->q); }',
'V4 r[2]; for (int i = 0; i < 2; i++) r[i] = z[i].q; const V4 a = vec_min(r[0], r[1]); const V4 b = vec_max(vec_sld(r[0], r[0], 0), r[1]);',
'const volatile hkV* zz = z; const V4 a = vec_min(*(V4*)&zz[0], z[1].q); const V4 b = vec_max(vec_sld(z[0].q, z[0].q, 0), z[1].q);',
'const V4 a = vec_min(vec_ld(0, &z[0].q), vec_ld(0, &z[1].q)); const V4 y = vec_ld(0, &z[0].q); const V4 b = vec_max(vec_sld(y, y, 0), vec_ld(0, &z[1].q));',
'const V4 a = vec_min(vec_ld(0, (float*)&z[0]), vec_ld(16, (float*)&z[0])); const V4 y = vec_ld(0, (float*)&z[0]); const V4 b = vec_max(vec_sld(y, y, 0), vec_ld(16, (float*)&z[0]));',
'V4 a, b; { typedef vector unsigned int U4; const U4 c = *(U4*)&z[0]; a = vec_min((V4)c, z[1].q); b = vec_max(vec_sld((V4)c, (V4)c, 0), z[1].q); }',
'V4 a, b; { typedef vector unsigned int U4; a = vec_min(*(V4*)&z[0], *(V4*)&z[1]); const U4 c = *(U4*)&z[0]; b = vec_max((V4)vec_sld(c, c, 0), z[1].q); }']
ST=['hkV& v = o[1]; o[0].q = vec_sub(a, k); v.q = b; v.q = vec_add(b, k);','hkV& v = o[1]; v.q = b; o[0].q = vec_sub(a, k); v.q = vec_add(b, k);']
J=[(s.replace(E,m+' '+t),(a,b)) for (a,m),(b,t) in itertools.product(enumerate(MM),enumerate(ST))]
ev(J,out='hp/jv3',top=9); raw(open(S+'/hp/jv3.cpp').read(),n=0,m=60)
