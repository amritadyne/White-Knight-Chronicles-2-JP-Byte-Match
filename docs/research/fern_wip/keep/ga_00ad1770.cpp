#include "wkc2.h"
#include "wkc2.h"
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
#include <ppu_intrinsics.h>
static inline u32 ld(u32* p) { u32 v = *(volatile u32*)p; __isync(); return v; }
static inline bool cas(u32* p, u32 o, u32 n) { u32 r; do { r = (u32)__lwarx((volatile u32*)p); if (r != o) break; } while (!__stwcx((volatile u32*)p, n)); return r == o; }
static inline void dec(u32* p, int d) { u32 n, o = ld(p); n = o - 1; while (!cas(p, o, n)) o = ld(p); n = o - 1; }
struct An { u32 v; u32 g() { return ld(&v); } void d() { dec(&v, -1); } };
extern "C" { bool fn_00c5f334(void*); bool fn_00c5eb70(void*); void fn_00adfe40(void*); void fn_00adfd88(void*); void fn_00adfcd8(void*); void fn_00ae04ec(void*); int fn_01058b08(int); void fn_00ad88bc(void*, const char*, const char*); void fn_00acaa14(void*, int, int); void fn_00ad8d6c(void*); int fn_00aca6b4(void*, int); }
struct SG { u32 z[2]; struct Al* al; u32 z2[3]; u32 fl; }; extern SG sg __asm__("lbl_SG");
struct Al { virtual void v0(); virtual void v1(void*, u32, int, int); };
struct U { u16 a, b; };
struct M { u32 z[10]; };
struct T { u32 z[50]; M m; M c; u8 z2[76]; bool fl; u8 z4[99]; An n; };
void f(T* t, U u) { if (likely(fn_00c5f334(t))) { fn_00adfe40(&t->m); An* a = &t->n; if (a->g()) { a->d(); t->fl = true; fn_00adfcd8(&t->c); } fn_00adfd88(&t->m); } }
// as ._Z1fP1T1U 00ad1770
