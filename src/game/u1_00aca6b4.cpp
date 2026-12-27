#include "wkc2.h"
#include <ppu_intrinsics.h>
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
struct T_00aca6b4; struct Op_00aca6b4; struct Ba_00aca6b4 { u32 z[38]; volatile u32 st; }; struct Op_00aca6b4 : Ba_00aca6b4 { T_00aca6b4* t; u32 z2[4]; s64 v; };
struct Oq_00aca6b4 { u32 z[38]; volatile u32 st; T_00aca6b4* t; u32 z2[4]; s64 v; };
extern "C" bool fn_00c5eb70(const void*); extern "C" void fn_00ad536c(T_00aca6b4*, const void*);
extern "C" { static __attribute__((noinline)) int stub_fn_00aca4e8(u32 a0, void* a1, s64 a2) { int r; __asm__("" : "=r"(r) : "r"(a0), "r"(a1), "r"(a2)); stub_any(); return r; } }
int f_00aca6b4(Ba_00aca6b4* x, s64* o) { if (unlikely(x == 0)) return 0x8001070a; fn_00c5eb70(x); Op_00aca6b4* q = (Op_00aca6b4*)x; int r = stub_fn_00aca4e8(1, &q, 0); ld(&x->st); if (o) *o = ((Oq_00aca6b4*)x)->v; fn_00ad536c(((Op_00aca6b4*)x)->t, x); return r; }
// as ._Z10f_00aca6b4P11Ba_00aca6b4Px 00aca6b4
