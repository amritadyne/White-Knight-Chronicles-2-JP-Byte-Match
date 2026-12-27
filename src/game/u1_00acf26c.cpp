extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
#include <ppu_intrinsics.h>
static inline u32 ld(volatile u32* p) { u32 v = *p; __isync(); return v; }
static inline bool cas(volatile u32* p, u32 o, u32 n) { u32 r; do { r = __lwarx(p); if (r != o) break; } while (!__stwcx(p, n)); return r == o; }
static inline u32 casr(volatile u32* p, u32 o, u32 n) { u32 r; do { r = __lwarx(p); if (r != o) break; } while (!__stwcx(p, n)); return r; }
static inline int casi(volatile u32* p, u32 o, u32 n) { do { u32 r = __lwarx(p); if (r != o) return (int)r; } while (!__stwcx(p, n)); return (int)o; }
static inline void add(volatile u32* p, int d) { u32 o; do { o = ld(p); } while (unlikely(!cas(p, o, o + d))); }
static inline void orf(volatile u32* p, u32 f) { u32 o; do { o = ld(p); } while (unlikely(!cas(p, o, o | f))); }
struct Q_00acf26c { u8 z[140]; u32 n; }; struct T_00acf26c { u8 z[328]; Q_00acf26c* q; u8 z1[160]; s64* w; s64 mx; u8 z2[48]; volatile u32 cnt; };
static inline u32 inc(volatile u32* p) { u32 o; do { o = ld(p); } while (unlikely(!cas(p, o, o + 1))); return o; }
static inline s64 ab(s64 v) { return v < 0 ? -v : v; }
static inline s64 mx0(s64 v) { return v & (~v >> 63); }
void f_00acf26c(T_00acf26c* t, const int* k, s64 v) { volatile u32* c = &t->cnt; add(c, 1); u32 n = t->q->n; s64 s = 0, sw = 0; for (u32 i = 0; i < n; i++) { s64 x = k[i]; s += x; sw += x * t->w[i]; } if (s != 0) { s64 d = (v - sw) / 10; s64 q = d / s; for (u32 i = 0; i < n; i++) { t->w[i] = mx0(q * k[i] + t->w[i]); } if (ld(c) > 1000) { s64 e = ab(d); if (t->mx < e) t->mx = e; } } }
// as ._Z10f_00acf26cP10T_00acf26cPKix 00acf26c
