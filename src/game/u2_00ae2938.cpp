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
struct M_00ae2938 { u64 z[5]; }; struct T_00ae2938 { u8 z[288]; M_00ae2938 m; };
struct Fh_00ae2938 { u32 z[2]; T_00ae2938* t; u32 z1[13]; s64 pos; s64 sz; u32 fl; int n; };
extern "C" { bool fn_00c5f30c(Fh_00ae2938*); bool fn_00c5f334(T_00ae2938*); void fn_00adfe40(M_00ae2938*); void fn_00adfd88(M_00ae2938*); }
static inline void so(s64* o, s64 v) { if (o) *o = v; }
int f_00ae2938(Fh_00ae2938* h, s64 off, u8 w, s64* out) { if (unlikely(!fn_00c5f30c(h)) || unlikely(!fn_00c5f334(h->t))) return 0x80010706; M_00ae2938* m = &h->t->m; fn_00adfe40(m); int r = 0; s64 p = off; switch (w) { case 0: p = off; break; case 1: p = off + h->pos; break; case 2: p = off + h->sz; break; default: r = 0x80010707; break; } if (unlikely(p < 0) || !unlikely(h->sz >= p)) r = 0x8001070b; if (likely(r == 0)) h->pos = p; if (out) *out = h->pos; fn_00adfd88(m); return r; }
// as ._Z10f_00ae2938P11Fh_00ae2938xhPx 00ae2938
