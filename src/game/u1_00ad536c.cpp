extern "C" void stub_any();
#include "wkc2.h"
#include "wkc2.h"
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
#include <ppu_intrinsics.h>
static inline u32 ld(volatile u32* p) { u32 v = *p; __isync(); return v; }
static inline bool cas(volatile u32* p, u32 o, u32 n) { u32 r; do { r = __lwarx(p); if (r != o) break; } while (!__stwcx(p, n)); return r == o; }
static inline u32 casr(volatile u32* p, u32 o, u32 n) { u32 r; do { r = __lwarx(p); if (r != o) break; } while (!__stwcx(p, n)); return r; }
static inline void add(volatile u32* p, int d) { u32 o; do { o = ld(p); } while (unlikely(!cas(p, o, o + d))); }
static inline void orf(volatile u32* p, u32 f) { u32 o; do { o = ld(p); } while (unlikely(!cas(p, o, o | f))); }
extern "C" { bool fn_00c5f334(void*); bool fn_00c5eb70(void*); void fn_00adfe40(void*); void fn_00adfd88(void*); void fn_00adfcd8(void*); void fn_00ae04ec(void*); int fn_01058b08(int); void fn_00ad88bc(void*, const char*, const char*); void fn_00acaa14(void*, int, int); void fn_00ad8d6c(void*); int fn_00aca6b4(void*, int); }
struct SG_00ad536c { u32 z[2]; struct Al_00ad536c* al; u32 z2[3]; u32 fl; }; extern SG_00ad536c sg __asm__("lbl_SG");
struct Al_00ad536c { virtual void v0(); virtual void v1(void*, u32, int, int); };
struct T_00ad536c; struct X_00ad536c { X_00ad536c* nx; u32 z[11]; u32 fl; };
struct M_00ad536c { u64 z[5]; };
static inline bool rm(X_00ad536c** h, X_00ad536c* x) { X_00ad536c* const y = x; if (!likely(x != 0)) return false; X_00ad536c** p = h; X_00ad536c* c = *p; while (true) { if (c == y) break; if (c == 0) return false; p = &c->nx; c = *p; } if (x == 0) return false; *p = x->nx; x->nx = 0; return true; }
struct T_00ad536c { u64 z[15]; M_00ad536c m; u32 z2[95]; X_00ad536c* l; };
extern "C" { static __attribute__((noinline)) void stub_fn_00ad1628(T_00ad536c* a0, X_00ad536c* a1) { __asm__ volatile("" : : "r"(a0), "r"(a1) : "memory"); stub_any(); } }
static inline bool okk(T_00ad536c* t, X_00ad536c* x) { return fn_00c5f334(t) && fn_00c5eb70(x); }
void f_00ad536c(T_00ad536c* t, X_00ad536c* x) { if (unlikely(!fn_00c5f334(t)) || unlikely(!fn_00c5eb70(x))) return; orf(&x->fl, 0x300); fn_00adfe40(&t->m); if (rm(&t->l, x)) { fn_00adfd88(&t->m); stub_fn_00ad1628(t, x); return; } fn_00adfd88(&t->m); }
// as ._Z10f_00ad536cP10T_00ad536cP10X_00ad536c 00ad536c
