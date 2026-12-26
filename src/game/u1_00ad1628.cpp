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
struct SG_00ad1628 { u32 z[2]; struct Al_00ad1628* al; u32 z2[3]; u32 fl; }; extern SG_00ad1628 sg __asm__("lbl_SG");
struct Al_00ad1628 { virtual void v0(); virtual void v1(void*, u32, int, int); };
struct T_00ad1628; struct X_00ad1628 { X_00ad1628* nx; u32 z[6]; u32 fl; u32 z2[31]; T_00ad1628* ow; u32 z3[15]; u32 mg; };
struct T_00ad1628 { u32 z[130]; u32 hd; u32 z2[5]; u32 n; };
extern "C" { void fn_00aca3e8(void*); void fn_00acf114(void*, int); void fn_00ae268c(void*); }
extern "C" { static __attribute__((noinline)) Al_00ad1628* stub_fn_00acf1b0(T_00ad1628* a0) { Al_00ad1628* r; __asm__("" : "=r"(r) : "r"(a0)); stub_any(); return r; } }
static inline X_00ad1628* pcas(volatile u32* p, X_00ad1628* o, X_00ad1628* n) { X_00ad1628* r; do { r = (X_00ad1628*)__lwarx((volatile u32*)p); if (r != o) break; } while (!__stwcx((volatile u32*)p, (u32)n)); return r; }
static inline int cs(volatile u32* p, u32 o, u32 n) { do { u32 r = __lwarx(p); if ((u32)o != (u32)r) return (int)r; } while (!__stwcx(p, n)); return (int)o; }
static inline void push(volatile u32* h, X_00ad1628* x) { X_00ad1628* o; do { o = (X_00ad1628*)ld(h); x->nx = (X_00ad1628*)o; } while (unlikely((int)cs(h, (u32)o, (u32)x) != (int)o)); }
void f_00ad1628(T_00ad1628* t, X_00ad1628* x) { fn_00acaa14(x, 2, 0); add(&t->n, -1); if (unlikely(x->fl & 0x800)) { x->mg = 0x66696f53; Al_00ad1628* al = stub_fn_00acf1b0(t); al->v1(x, 0x10400303, 0, 0); } else { fn_00aca3e8(x); x->ow = t; push(&t->hd, x); } }
// as ._Z10f_00ad1628P10T_00ad1628P10X_00ad1628 00ad1628
