// flags: -O2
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
struct SG { u32 z[2]; struct Al* al; u32 z2[3]; u32 fl; }; extern SG sg __asm__("lbl_SG");
struct Al { virtual void v0(); virtual void v1(void*, u32, int, int); };
extern "C" void fn_00ad9340(void*);
static inline s64 tb() { s64 t; __asm__ volatile("1: mftb %0; cmpwi 7,%0,0; beq- 7,1b" : "=r"(t) : : "cr7"); return t; }
struct M { u32 z[10]; };
struct In { u32 z[2]; void* op; u32 z3; s64 t0, t1; u32 w32; struct Q { u32 a; volatile u32 b; }* q; };
struct T { u32 z[14]; M a; u32 z2[26]; M b; M c; u8 z3[76]; bool fl; u8 z4[127]; u32 n;
 void sig() { fn_00adfe40(&b); fl = true; fn_00adfcd8(&c); fn_00adfd88(&b); }
 void done(In* p) { if (fn_00c5f334(this)) {} volatile u32* q_ = &n; add(q_, 1); fn_00adfe40(&a); p->q->b; p->t1 = tb(); fn_00adfe40(&b); fl = true; fn_00adfcd8(&c); fn_00adfd88(&b); fn_00adfd88(&a); } };
static inline void st(In* p) { p->t0 = tb(); if (unlikely(sg.fl & 1)) fn_00ad9340(p->op); }
int f(T* t, u32, u8 ev, In* p) { unsigned long long h__ = (u32)t; int r = 0x80010707; switch (ev) { case 2: case 3: fn_00c5eb70(p->op); if (ev == 2) st(p); else { ((T*)(u32)h__)->done(p); } r = 0; } return r; }
// as ._Z1fP1TjhP2In 00ad8024
