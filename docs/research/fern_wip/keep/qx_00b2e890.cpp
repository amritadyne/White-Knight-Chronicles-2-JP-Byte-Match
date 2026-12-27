#include "wkc2.h"
struct Sb { u32 z[15]; }; struct Gm { u32 rw; Sb b[31]; u64 m[3]; };
struct Qi { u32 a, b, c, d; };
extern "C" { int fn_00b31d50(void*); void* fn_00b2e4dc(u32, u32); void fn_00b2e380(void*, u32); u32 fn_00b31d7c(void*, Qi*, u32, u32); }

extern Gm g_01550498_;
struct Av { Qi* p; u32 n; Av(u32 k) : n(k) { p = (Qi*)fn_00b2e4dc(n * 16, 16); } void fr() { fn_00b2e380(p, n * 16); } };
static inline void cp(Qi& d, const Qi& s) { d.a = s.a; d.b = s.b; d.c = s.c; d.d = s.d; } static inline void cp(Qi* d, const Qi* s) { d->d = s->d; d->a = s->a; d->b = s->b; d->c = s->c; }
u32 f(u32 x, Qi* out, u32 mx) { if (x > 31) __asm__ volatile ("tw 31,1,1"); Sb* b = g_01550498_.b + x; u32 n = fn_00b31d50(b) + 16; void* q0 = fn_00b2e4dc(n * 16, 16); Qi* q = (Qi*)q0; u32 k = fn_00b31d7c(b, (Qi*)q0, n, 0); Qi* s = q; Qi* o = out; for (u32 i = 0; i < k; i++) { if (i == mx) { k = i; break; } *o++ = *s++; } fn_00b2e380(q0, n * 16); return k; }
// as ._Z1fjP2Qij 00b2e890
