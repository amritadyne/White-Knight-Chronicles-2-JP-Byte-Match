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

struct Cu_00ae4680 { u16 tg; u16 fl; u32 sz; u32 w8, w12, w16, w20, w24, w28, w32; }; struct Hd_00ae4680 { u16 tg; u16 fl; u32 sz; };
extern "C" { void fn_00c5f414(u16*); void fn_00c5f42c(u32*); u32 fn_00bc8710(const char*) __attribute__((pure)); }
static inline u32 rd(const void*& q) { u32 v = *(const u32*)q; q = (const char*)q + 4; return v; }

u32 f_00ae4680(Cu_00ae4680* c, const u8* p, bool swap) { c->tg = *(const u16*)p; const u16* h = (const u16*)(p + 2); c->fl = *h; c->sz = *(const u32*)(h + 1); c->w8 = 0; c->w12 = 0; c->w16 = 0; c->w20 = 0; c->w24 = 0; c->w28 = 0; const u8* q = p + 8; if (swap) { fn_00c5f414(&c->tg); fn_00c5f414(&c->fl); fn_00c5f42c(&c->sz); } u32 n; if (c->fl) { if (c->fl & 1) { c->w28 = *(const u32*)q; q += 4; } if (c->fl & 4) { c->w8 = *(const u32*)q; q += 4; } if (c->fl & 8) { c->w12 = *(const u32*)q; q += 4; } if (c->fl & 16) { c->w16 = *(const u32*)q; q += 4; } if (c->fl & 32) { c->w20 = q - p; q += (fn_00bc8710((const char*)q) + 4) & ~3; } if (c->fl & 64) { c->w24 = q - p; q += (fn_00bc8710((const char*)q) + 4) & ~3; } if (swap) { fn_00c5f42c(&c->w28); fn_00c5f42c(&c->w8); fn_00c5f42c(&c->w12); fn_00c5f42c(&c->w16); } } n = q - p; if (c->fl & 128) n = (q - p + 15) & ~15; else n = (q - p + 3) & ~3; c->w32 = c->w28 = n; return n & ~3; }
// as ._Z10f_00ae4680P11Cu_00ae4680PKhb 00ae4680
