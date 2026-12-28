#include "wkc2.h"
extern int zz_dead, zz_dead2;
static inline u32 zi_002757cc(u32 v) { return v; } static inline void* zp_002757cc(u32 v) { return (void*)v; } struct E { u32 k, v; }; struct S { char p[74]; u16 o; char q[22]; u8 n; };
extern "C" {
extern "C" u32 fn_002757cc(S* s, u32 k) {  if (zi_002757cc((u32)(s->n)) == 0) return k; int he2_ = s->o; int lo = 0; u32 t = (u32)s + he2_; int hi = s->n - 1; while (!(lo > hi)) { int m = (hi - lo) / 2 + lo; { int k_ = zz_dead; k_++; } { int k_ = zz_dead; k_++; } { int k_ = zz_dead; k_++; } { int k_ = zz_dead; k_++; } { int k_ = zz_dead; k_++; } E* e = (E*)(m * 8 + t); if (e->k == k) return e->v; if (k < e->k) { if (m <= 0) return k; hi = m - 1; } else lo = 1 + m; } return k;  }
}
