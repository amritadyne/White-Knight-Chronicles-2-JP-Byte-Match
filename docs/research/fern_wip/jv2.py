from hv1 import *; import itertools
s=open(S+'/hp/ju8.cpp').read(); init('00d8b37c',s)
E='{ hkV &u = o[0], &v = o[1]; u.q = vec_min(z[0].q, z[1].q); v.q = vec_max(vec_sld(z[0].q, z[0].q, 0), z[1].q); u.q = vec_sub(u.q, k); v.q = vec_add(v.q, k); }'; assert E in s
F1=['o[0].q = vec_sub(vec_min(z[0].q, z[1].q), k);','{ const V4 a = vec_min(z[0].q, z[1].q); o[0].q = a; o[0].q = vec_sub(a, k); }','{ hkV& u = o[0]; u.q = vec_min(z[0].q, z[1].q); u.q = vec_sub(u.q, k); }']
F2=['v.q = vec_add(vec_max(vec_sld(z[0].q, z[0].q, 0), z[1].q), k);','{ const V4 a = vec_max(vec_sld(z[0].q, z[0].q, 0), z[1].q); v.q = a; v.q = vec_add(a, k); }','v.q = vec_max(vec_sld(z[0].q, z[0].q, 0), z[1].q); v.q = vec_add(v.q, k);','{ const V4 a = vec_sld(z[0].q, z[0].q, 0); v.q = a; v.q = vec_add(vec_max(a, z[1].q), k); }','v.q = z[0].q; v.q = vec_add(vec_max(vec_sld(v.q, v.q, 0), z[1].q), k);']
G=['hkV& v = o[1]; %s %s','hkV& v = o[1]; %s v.q = k; %s','hkV& v = o[1]; v.q = k; %s %s','hkV& v = o[1]; v.q = z[0].q; %s %s','hkV& v = o[1]; %s v.q = z[1].q; %s','hkV& v = o[1]; v.q = z[1].q; %s %s']
J=[(s.replace(E,g%(a,b)),(i,j,k)) for (i,a),(j,b),(k,g) in itertools.product(enumerate(F1),enumerate(F2),enumerate(G))]
ev(J,out='hp/jv2',top=5); raw(open(S+'/hp/jv2.cpp').read(),n=0,m=60)
