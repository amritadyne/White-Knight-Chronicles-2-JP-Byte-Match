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

struct St { bool ok; u32 bi; int zi; s64 off; u32 nz; u32 last; }; struct T { u32 z[6]; u32 te; u32 nt; u32 bs; u32 z1[5]; u8 bw; };
extern "C" { static __attribute__((noinline)) s64 fn_00ae1940(const u8* a, int n) { s64 r; __asm__("" : "=r"(r) : "r"(a), "r"(n)); stub_any(); return r; } static __attribute__((noinline)) s64 fn_00ae1970(const u8* a) { s64 r; __asm__("" : "=r"(r) : "r"(a)); stub_any(); return r; } }
static inline bool gt(u32 a, u32 b) { return a > b; }
static inline bool sm(const St* s, u32 bi, u32 idx) { if (s->ok && s->bi == bi && idx >= s->zi) return true; return false; } static inline bool sm2(const St* s, u32 bi, u32 idx) { return s->ok && s->bi == bi && idx >= s->zi; }
static inline bool sm3(const St* s, u32 bi, u32 idx) { if (!s->ok) return false; if (s->bi != bi) return false; return idx >= s->zi; }

int f(T* t, const u8* base, const u8* e, St* s, u32 idx, s64* osz, s64* ooff, bool* cmp) { u32 bi = (u32)(e - (const u8*)base) / t->te; int same = 0; if (s->ok && s->bi == bi) same = idx >= s->zi;
if (!likely(same)) { u64 n = fn_00ae1940(e + 20, 5); s->ok = true; s->bi = bi; s->zi = 0; s->off = fn_00ae1940(e + 25, 5); s->nz = (n + t->bs - 1) / t->bs; if (s->nz != 0) s->nz--; s->last = n % t->bs; }
u32 tb = t->nt * t->te; s64 zi = fn_00ae1970(e); u8 bw = t->bw; if (unlikely(zi == -1)) { *osz = t->bs; *cmp = false; *ooff = fn_00ae1940(e + 25, 5) + (u32)(idx * t->bs); return 1; }
const u8* p = tb + base + zi * t->bw + s->zi * t->bw; const s64 full = (s64)1 << (t->bw * 8); for (u32 k = s->zi; idx > k; k = s->zi) { s64 z = fn_00ae1940(p, t->bw); s->off += z + (z == 0) * full; s->zi++; p += t->bw; }
s64 sz = fn_00ae1940(p, t->bw); if (sz == 0) { *cmp = false; sz = full; } else if (unlikely(s->nz == idx) && unlikely((u32)s->last == sz)) *cmp = false; else *cmp = true;
*osz = sz; *ooff = s->off; return 1; }
// as ._Z1f 0