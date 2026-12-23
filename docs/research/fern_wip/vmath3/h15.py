import hdr, itertools; from hdr import *
N={'to':'static inline void nz(hk_col* o) { o->v = vec_madd(o->v, vec_splat(hk_rsqrt(hk_dot3(o->v, o->v)), 0), (vector float){0, 0, 0, 0}); }',
'l':'static inline void nz(hk_col* o) { vf4 s = vec_splat(hk_rsqrt(hk_dot3(o->v, o->v)), 0); o->v = vec_madd(o->v, s, (vector float){0, 0, 0, 0}); }',
'q':'static inline void nz(hk_col* o) { vf4 q = o->v; o->v = vec_madd(q, vec_splat(hk_rsqrt(hk_dot3(q, q)), 0), (vector float){0, 0, 0, 0}); }'}
A={'s':'r.c0 = x; nz(&r.c0); r.c1 = y; nz(&r.c1);','b':'r.c0 = x; r.c1 = y; nz(&r.c0); nz(&r.c1);','i':'(&r.c0)[0] = x; nz(&r.c0 + 0); (&r.c0)[1] = y; nz(&r.c0 + 1);','ib':'(&r.c0)[0] = x; (&r.c0)[1] = y; nz(&r.c0 + 0); nz(&r.c0 + 1);'}
C={'d':'r.c2.v = cross3(r.c0.v, r.c1.v);','i':'(&r.c0)[2].v = cross3((&r.c0)[0].v, (&r.c0)[1].v);'}
for n,a,c in itertools.product(N,A,C):
  for ret in ('void','void*'):
    b=N[n]+'\n%s fn_00e609b4(char* o, hk_mat3& a, hk_mat3& b, const hk_col& x, const hk_col& y) { hk_mat3 r; %s %s hk_mat_inv_mul((hk_mat3*)(o + 32), a, r); hk_mat_inv_mul((hk_mat3*)(o + 80), b, r); %s}'%(ret,A[a],C[c],'return o + 80; ' if '*' in ret else '')
    print(n,a,c,ret,end=' '); run({'':[]},{0xe609b4:b})
