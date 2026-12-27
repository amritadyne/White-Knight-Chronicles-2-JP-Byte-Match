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
struct SG_00ad1770 { u32 z[2]; struct Al_00ad1770* al; u32 z2[3]; u32 fl; }; extern SG_00ad1770 sg __asm__("lbl_SG");
struct Al_00ad1770 { virtual void v0(); virtual void v1(void*, u32, int, int); };
struct U_00ad1770 { u16 a, b; };
struct M_00ad1770 { u32 z[10]; };
struct T_00ad1770 { u32 z[50]; M_00ad1770 m; M_00ad1770 c; u8 z2[76]; bool fl; u8 z4[99]; u32 n; };
void f_00ad1770(T_00ad1770* t, U_00ad1770 u) { if (likely(fn_00c5f334(t))) { fn_00adfe40(&t->m); if (ld(&t->n) != 0) { add(&t->n, -1); t->fl = true; fn_00adfcd8(&t->c); } fn_00adfd88(&t->m); } }
// as ._Z10f_00ad1770P10T_00ad177010U_00ad1770 00ad1770
