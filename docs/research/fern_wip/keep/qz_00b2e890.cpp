#include "wkc2.h"
struct Sb { u32 z[15]; }; struct Ref { u32 v; Ref& operator=(const Ref& o) { v = o.v; return *this; } }; struct Qi { u32 a; u32 b; u32 c; u32 d; };
extern "C" { u32 fn_00b31d50(void*); void* fn_00b2e4dc(u32, u32); void fn_00b2e380(void*, u32); u32 fn_00b31d7c(void*, Qi*, u32, u32); }
extern u32 rw_; extern Sb g_b[31]; extern u64 g_m[3];
u32 rw_; Sb g_b[31]; u64 g_m[3];
Sb* q0(u32 i) { rw_ = 0; return g_b + i; }
u32 f(u32 x, Qi* out, int mx) { if (x > 31) __asm__ volatile ("tw 31,1,1"); Sb* b = g_b + x; u32 n = fn_00b31d50(b) + 16; void* q0 = fn_00b2e4dc(n * 16, 16); u32 k = fn_00b31d7c(b, (Qi*)q0, n, 0); Qi* s = (Qi*)q0; Qi* o = out; for (int i = 0; i < k; i++) { if (i == mx) { k = i; break; } *o = *s; s++; o++; } fn_00b2e380(q0, n * 16); return k; }
// as ._Z1fjP2Qii 00b2e890
