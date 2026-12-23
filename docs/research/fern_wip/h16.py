import hdr; from hdr import *
G='static inline void nz(hk_col* o) { vf4 s = vec_splat(hk_rsqrt(hk_dot3(o->v, o->v)), 0); o->v = vec_madd(o->v, s, (vector float){0, 0, 0, 0}); }\n'
H='void fn_00e609b4(char* o, hk_mat3& a, hk_mat3& b, const hk_col& x, const hk_col& y) { hk_mat3 r; '
T=' hk_mat_inv_mul((hk_mat3*)(o + 32), a, r); hk_mat_inv_mul((hk_mat3*)(o + 80), b, r); }'
L={'pv':'r.c0.v = x.v; r.c1.v = y.v; nz(&r.c0); nz(&r.c1); r.c2.v = cross3(r.c0.v, r.c1.v);',
'loc':'vf4 p = x.v, q = y.v; p = vec_madd(p, vec_splat(hk_rsqrt(hk_dot3(p, p)), 0), (vector float){0, 0, 0, 0}); q = vec_madd(q, vec_splat(hk_rsqrt(hk_dot3(q, q)), 0), (vector float){0, 0, 0, 0}); r.c0.v = p; r.c1.v = q; r.c2.v = cross3(p, q);',
'loc2':'hk_col p = x, q = y; nz(&p); nz(&q); r.c0 = p; r.c1 = q; r.c2.v = cross3(p.v, q.v);',
'ix':'(&r.c0)[0].v = x.v; (&r.c0)[1].v = y.v; nz(&(&r.c0)[0]); nz(&(&r.c0)[1]); (&r.c0)[2].v = cross3((&r.c0)[0].v, (&r.c0)[1].v);',
'loc3':'hk_col p = x, q = y; nz(&p); nz(&q); (&r.c0)[0].v = p.v; (&r.c0)[1].v = q.v; (&r.c0)[2].v = cross3((&r.c0)[0].v, (&r.c0)[1].v);'}
for k,b in L.items(): print(k,end=' '); run({'':[]},{0xe609b4:G+H+b+T})
