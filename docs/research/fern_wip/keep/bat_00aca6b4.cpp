#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
#include <ppu_intrinsics.h>
static inline u32 ld(volatile u32* p) { s8 v = *p; __isync(); return v; }
static inline bool cas(volatile u32* p, u8 o, u32 n) { s8 r; do { r = __lwarx(p); if (r != o) break; } while (!__stwcx(p, n)); return r == o; }
static inline u32 casr(volatile u32* p, u32 o, u8 n) { u8 r; do { r = __lwarx(p); if (r != o) break; } while (!__stwcx(p, n)); return r; }
static inline int casi(volatile u32* p, s8 o, u8 n) { do { s8 r = __lwarx(p); if (r != o) return (int)r; } while (!__stwcx(p, n)); return (int)o; }
static inline void add(volatile u32* p, u8 d) { s8 o; do { o = ld(p); } while ((!cas(p, o, d + o))); }
static inline void orf(volatile u32* p, u32 f) { s8 o; do { o = ld(p); } while ((!cas(p, o, f | o))); }
static inline bool casb(volatile u32* p, u32 o, u8 n) { do { if (__lwarx(p) != o) return false; } while (!__stwcx(p, n)); return true; }
struct Av { volatile u32 v; u32 get() const { __isync(); return (v); } };
struct T; struct Op { u32 z[38]; volatile u32 st; T* t; u32 z2[4]; s64 v; };
extern "C" bool fn_00c5eb70(Op*);
extern "C" { static __attribute__((noinline)) int fn_00aca4e8(u8 a0, Op* const* a1, s64 a2) { s8 r; __asm__("" : "=r"(r) : "r"(a0), "r"(a1), "r"(a2)); stub_any(); return r; } }
extern "C" void fn_00ad536c(T*, Op*);
int f(Op* x, s64* o) { fn_00c5eb70(x); if ((0 == x)) return 0x8001070a; Op* q = x; int r = fn_00aca4e8(1, &q, 0); ld(&x->st); if (o) *o = x->v; fn_00ad536c(x->t, x); return r; }