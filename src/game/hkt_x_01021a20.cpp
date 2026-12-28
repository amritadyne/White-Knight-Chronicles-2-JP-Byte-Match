#include <altivec.h>
typedef vector float V;
struct V4_01021a20 { V q; inline void sub(const V4_01021a20& a) { q = vec_sub(q, a.q); } inline void add(const V4_01021a20& a) { q = vec_add(q, a.q); } };
struct M3_01021a20 { V4_01021a20 c0, c1, c2; V4_01021a20& col(int i) { return (&c0)[i]; } const V4_01021a20& col(int i) const { return (&c0)[i]; }
  inline void sub(const M3_01021a20& o) { col(0).sub(o.col(0)); col(1).sub(o.col(1)); col(2).sub(o.col(2)); } };
struct M6_01021a20 { M3_01021a20 m[2][2]; void op(const M6_01021a20& o); };
void M6_01021a20::op(const M6_01021a20& o) { m[0][0].sub(o.m[0][0]); m[0][1].sub(o.m[0][1]); m[1][0].sub(o.m[1][0]); m[1][1].sub(o.m[1][1]); }
// as ._ZN11M6_01021a202opERKS_ 01021a20
