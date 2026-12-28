#include <altivec.h>
struct M3_01021b84; extern "C" void fn_01057864(M3_01021b84*, const M3_01021b84*, const M3_01021b84*);
typedef vector float V;
struct V4_01021b84 { V q; inline void sub(const V4_01021b84& a) { q = vec_sub(q, a.q); } inline void add(const V4_01021b84& a) { q = vec_add(q, a.q); } };
struct M3_01021b84 { V4_01021b84 c0, c1, c2; void mul(const M3_01021b84& a, const M3_01021b84& b) { fn_01057864(this, &a, &b); } V4_01021b84& col(int i) { return (&c0)[i]; } const V4_01021b84& col(int i) const { return (&c0)[i]; }
  inline void add(const M3_01021b84& o) { col(0).add(o.col(0)); col(1).add(o.col(1)); col(2).add(o.col(2)); } };
extern "C" void fn_01057864(M3_01021b84*, const M3_01021b84*, const M3_01021b84*);
struct M6_01021b84 { M3_01021b84 m[2][2]; void op(const M6_01021b84& a, const M6_01021b84& b); };
void M6_01021b84::op(const M6_01021b84& a, const M6_01021b84& b) { for (int i = 0; i < 2; ++i) { M3_01021b84 t; for (int j = 0; j < 2; ++j) { t.mul(a.m[i][0], b.m[0][j]); m[i][j].mul(a.m[i][1], b.m[1][j]); m[i][j].add(t); } } }
// as ._ZN11M6_01021b842opERKS_S1_ 01021b84
