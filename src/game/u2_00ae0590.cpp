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

struct Tm_00ae0590 { double s; double d; }; extern Tm_00ae0590 tm __asm__("lbl_015502a0");
extern "C" { static __attribute__((noinline)) u64 stub_fn_00ade780(void) { u64 r; __asm__("" : "=r"(r)); stub_any(); return r; } }
static inline s64 tb() { s64 t; __asm__ volatile("1: mftb %0; cmpwi 7,%0,0; beq- 7,1b" : "=r"(t) : : "cr7"); return t; }
#define MX 0x7fffffffffffffffLL
static inline s64 tk_(s64 us) { return (u64)((double)us / tm.d); }
static inline u32 sb(u64 a, u64 b, u64* r) { *r = a - b; bool v = a < b; if (v) *r = 1; return v; }
static inline u32 ad(u64 a, u64 b, u64* r) { bool v; *r = a + b; if (a > MX - b) { *r = MX; v = true; } else { v = false; } return v; }
bool f_00ae0590(s64 x, u64* o) { u64 now = stub_fn_00ade780(); s64 t = tb(); bool v; if (x < t) { if (sb(now, tk_(t - x), o)) v = true; else v = false; } else { if (ad(now, tk_(x - t), o)) v = true; else v = false; } return !v; }
// as ._Z10f_00ae0590xPy 00ae0590
