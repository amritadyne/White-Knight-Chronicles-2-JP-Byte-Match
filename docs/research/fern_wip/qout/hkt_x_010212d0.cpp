#include <altivec.h>
typedef vector float V;
struct V4_010212d0 { V q; inline void mul(const struct M3_010212d0& m, const V4_010212d0& v); inline void sub(const V4_010212d0& a) { q = vec_sub(q, a.q); } inline void add(const V4_010212d0& a) { q = vec_add(q, a.q); } };
struct M3_010212d0 { V4_010212d0 c0, c1, c2; };
inline void V4_010212d0::mul(const M3_010212d0& m, const V4_010212d0& v) { V q0 = v.q; V z = (V){0.0f, 0.0f, 0.0f, 0.0f}; V t = vec_madd(vec_splat(q0, 0), m.c0.q, z); t = vec_madd(vec_splat(q0, 1), m.c1.q, t); q = vec_madd(vec_splat(q0, 2), m.c2.q, t); }
struct M6_010212d0 { M3_010212d0 m[2][2]; };
struct V6_010212d0 { V4_010212d0 a, b; void mul(const M6_010212d0& m, const V6_010212d0& v); };
void V6_010212d0::mul(const M6_010212d0& m, const V6_010212d0& v) { V4_010212d0 t0, t1; t0.mul(m.m[0][0], v.a); a.mul(m.m[0][1], v.b); t1.mul(m.m[1][0], v.a); b.mul(m.m[1][1], v.b); a.add(t0); b.add(t1); }
// as ._ZN11V6_010212d03mulERK11M6_010212d0RKS_ 010212d0
