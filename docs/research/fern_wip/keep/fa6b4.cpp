extern "C" void stub_any();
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
struct T; struct Op { u32 z[38]; volatile u32 st; T* t; u32 z2[4]; s64 v; };
extern "C" bool fn_00c5eb70(Op*); extern "C" void fn_00ad536c(T*, Op*);
extern "C" { static __attribute__((noinline)) int fn_00aca4e8(u32 a0, Op** a1, s64 a2) { int r; __asm__("" : "=r"(r) : "r"(a0), "r"(a1), "r"(a2)); stub_any(); return r; } }
static inline int w1(Op* x, s64 t) { return fn_00aca4e8(1, &x, t); }
static inline int wt(Op* const& x, s64 t) { return fn_00aca4e8(1, (Op**)&x, t); }
static inline void cl(Op* x) { fn_00ad536c(x->t, x); }
static inline void sy(const Op* x) { (void)x->st; __isync(); }
static inline void gt(s64* o, const Op* x) { if (o) *o = x->v; }
static inline void gu(Op* x, s64* o) { ld(&x->st); if (o) *o = x->v; }
static inline bool dn(Op* x) { return ld(&x->st) != 0; }
static inline int w0(Op* x) { if (unlikely(x == 0)) return 0x8001070a; fn_00c5eb70(x); return fn_00aca4e8(1, &x, 0); }
static inline int wx(Op* x, s64* o) { fn_00c5eb70(x); int r = fn_00aca4e8(1, &x, 0); ld(&x->st); if (o) *o = x->v; return r; }
int f(Op* x, s64* o) { if (unlikely(x == 0)) return 0x8001070a; fn_00c5eb70(x); Op* q = x; int r = fn_00aca4e8(1, &q, 0); sy(x); gt(o, x); fn_00ad536c(x->t, x); return r; }