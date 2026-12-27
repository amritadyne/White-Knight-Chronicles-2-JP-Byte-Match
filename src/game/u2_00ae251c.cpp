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
extern "C" void stub_any();

struct Al_00ae251c { virtual void* v0(u32, u32, int, int); }; struct Bk_00ae251c { Bk_00ae251c* nx; u32 us; }; struct A_00ae251c { Al_00ae251c* al; u32 tg; u32 bk; Bk_00ae251c* hd; u32 nb; u32 ct; };
extern "C" { void* fn_00bc8580(void*, const void*, u32); }
void* f_00ae251c(A_00ae251c* a, const void* s, u32 n, u32 l) { while (n + 8 + l <= a->bk) { for (Bk_00ae251c* b = (Bk_00ae251c*)a->hd; b != 0; b = (Bk_00ae251c*)b->nx) { u32 p = (l + ((u32)b + b->us) - 1) & -l; if ((int)((u32)b + a->bk) >= (int)p + (int)n) { a->ct++; b->us = p + n - (u32)b; fn_00bc8580((void*)p, s, n); return (void*)p; } } Bk_00ae251c* k = (Bk_00ae251c*)a->al->v0(a->bk, a->tg, 0, 0); if (k == 0) return 0; k->nx = a->hd; a->hd = (Bk_00ae251c*)k; k->us = 8; a->nb++; } return 0; }
// as ._Z10f_00ae251cP10A_00ae251cPKvjj 00ae251c
