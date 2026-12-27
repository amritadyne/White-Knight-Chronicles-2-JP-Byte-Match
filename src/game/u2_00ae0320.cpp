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

struct Tm_00ae0320 { double s; double d; }; extern Tm_00ae0320 tm __asm__("lbl_015502a0");
extern "C" u64 fn_00ade780(void);
static inline s64 tb() { s64 t; __asm__ volatile("1: mftb %0; cmpwi 7,%0,0; beq- 7,1b" : "=r"(t) : : "cr7"); return t; }
#define MX 0x7fffffffffffffffLL
static inline s64 tk_(u64 us) { return (u64)((double)us * tm.d); }
static inline int sb(s64 a, s64 b, s64* r) { *r = a - b; if (a < b) { *r = 1; return true; } return false; }
static inline int ad(s64 a, s64 b, s64* r) { *r = a + b; if (MX - b < a) { *r = MX; return true; } return false; }
int f_00ae0320(u64 x, s64* o) { if ((s64)x <= 0) { *o = 1; return 0; } u64 now = fn_00ade780(); s64 t = tb(); bool v = false; if ((u64)x < now) { if (sb(t, tk_(now - x), o)) v = true; } else { if (ad(t, tk_(x - now), o)) v = true; } return !v; }
// as ._Z10f_00ae0320yPx 00ae0320
