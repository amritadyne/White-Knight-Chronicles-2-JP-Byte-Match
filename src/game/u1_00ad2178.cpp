extern "C" void stub_any();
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
extern "C" void stub_any(); extern "C" void* memset(void*, int, __SIZE_TYPE__);
#include <altivec.h>
struct Nm_00ad2178 { const char* s; u32 h; }; struct Bf_00ad2178 { char s[256]; };
struct M_00ad2178 { u64 z[5]; }; struct C_00ad2178 { u64 z[3]; }; struct T_00ad2178; struct Op_00ad2178; struct Ev_00ad2178;
struct Md_00ad2178 { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void v4(); virtual void v5(Ev_00ad2178*); };
struct Op_00ad2178 { Op_00ad2178* nx; u32 z[6]; u32 fl; u32 z1[5]; Nm_00ad2178 n52; u32 z2; int ty; int er; Nm_00ad2178 nm; u8 z3[68]; u16 a148; u16 z4; u8 z5[40]; void* a192; };
struct Ev_00ad2178 { u32 z0, z1; Op_00ad2178* o; u32 z2[6]; int* ty; u16 k; u8 z3[22]; } __attribute__((aligned(16)));
struct T_00ad2178 { u8 z[200]; M_00ad2178 m; C_00ad2178 s; u8 z1[64]; Md_00ad2178* md; u8 z2[192]; Op_00ad2178* volatile hd; };
struct SG_00ad2178 { u32 z[2]; void* al; u16 mx; u16 z1; u32 z2[2]; u32 fl; }; extern SG_00ad2178 sg __asm__("lbl_0141c5d8");
extern "C" { void fn_00adfe40(M_00ad2178*); void fn_00adfd88(M_00ad2178*); void fn_00adfcd8(C_00ad2178*); bool fn_00ac85a8(const char*, Bf_00ad2178*); void fn_00acf114(Nm_00ad2178*, Bf_00ad2178*); void fn_00adea8c(const char*, ...); int fn_0105b048(void*); void fn_00ad9348(Op_00ad2178*); void fn_00ad9340(Op_00ad2178*);
static __attribute__((noinline)) Op_00ad2178* stub_fn_00ad20bc(T_00ad2178* a0, Op_00ad2178* a1) { Op_00ad2178* r; __asm__("" : "=r"(r) : "r"(a0), "r"(a1)); stub_any(); return r; } }
static inline Op_00ad2178* fail(T_00ad2178* t, Op_00ad2178* o, int e) { o->er = e; return stub_fn_00ad20bc(t, o); }
static inline void cp(Nm_00ad2178* d, const Nm_00ad2178* n) { u32 s = (u32)n->s; u32 r = 0; if (*(const u8*)s != 0) r = s; d->h = n->h; d->s = (const char*)r; }
static inline bool rg(u32 p) { if (p - 0xc0000000u <= 0x10000000u) return true; return p > 0xdfffffffu; }
static inline const char* gs(Nm_00ad2178* n) { return n->s; }
static inline bool isf(const int* p) { return (u32)(*p - 10) <= 1 || *p == 6 || *p == 7 || *p == 17; }
static inline Op_00ad2178* casp(volatile u32* p, Op_00ad2178* o, Op_00ad2178* n) { return (Op_00ad2178*)casi(p, (u32)o, (u32)n); }
static inline bool casq(volatile u32* p, Op_00ad2178* o, Op_00ad2178* n) { return (Op_00ad2178*)casi(p, (u32)o, (u32)n) == o; }
typedef Op_00ad2178* volatile VP;
static inline Op_00ad2178* lp(VP* p) { Op_00ad2178* o = *p; __asm__ volatile("isync" : : : "memory"); return o; }
static inline Op_00ad2178* q1(VP* p, Op_00ad2178* o, Op_00ad2178* n) { return (Op_00ad2178*)casr((volatile u32*)p, (u32)o, (u32)n); }
static inline Op_00ad2178* q2(VP* p, Op_00ad2178* o, Op_00ad2178* n) { return (Op_00ad2178*)casi((volatile u32*)p, (u32)o, (u32)n); }
static inline bool q3(VP* p, Op_00ad2178* o, Op_00ad2178* n) { return cas((volatile u32*)p, (u32)o, (u32)n); }
static inline bool q4(Op_00ad2178* o, VP* p) { return cas((volatile u32*)p, (u32)o, 0); }
static inline Op_00ad2178* q5(VP* p, Op_00ad2178* o, Op_00ad2178* n) { do { Op_00ad2178* r = (Op_00ad2178*)__lwarx((volatile u32*)p); if (r != o) return r; } while (!__stwcx((volatile u32*)p, (u32)n)); return o; }
static inline Op_00ad2178* q6(VP* p, Op_00ad2178* o, Op_00ad2178* n) { Op_00ad2178* r; do { r = (Op_00ad2178*)__lwarx((volatile u32*)p); if (r != o) break; } while (!__stwcx((volatile u32*)p, (u32)n)); return r; }
static inline bool q7(Op_00ad2178* o, VP* p, Op_00ad2178* n) { return cas((volatile u32*)p, (u32)o, (u32)n); }
static inline Op_00ad2178* q8(Op_00ad2178* o, VP* p, Op_00ad2178* n) { return (Op_00ad2178*)casi((volatile u32*)p, (u32)o, (u32)n); }
static inline void push(T_00ad2178* t, Op_00ad2178* o) { VP* p = &t->hd; Op_00ad2178* x; do { x = lp(p); o->nx = x; } while (unlikely(!q3(p, x, o))); }
static inline void wk(T_00ad2178* t) { fn_00adfe40(&t->m); fn_00adfcd8(&t->s); fn_00adfd88(&t->m); }
static inline void go(T_00ad2178* t, Op_00ad2178* o) { push(t, o); wk(t); }
Op_00ad2178* f_00ad2178(T_00ad2178* t, Op_00ad2178* o) { if (unlikely((o->fl & 0xffffc700) != 0)) { o->fl &= 14591; return fail(t, o, 0x80010707); }
if (unlikely(rg((u32)o->a192))) o->fl |= 32; if (unlikely(fn_0105b048(o->a192) != 0)) o->fl |= 64;
Nm_00ad2178* m = &o->nm; if (m->s) { Bf_00ad2178 b; if ((!fn_00ac85a8(m->s, &b))) { fn_00adea8c("Op path too long or invalid: '%s'\n", m->s); return fail(t, o, 0x80010705); } fn_00acf114(&o->n52, &b); cp(m, &o->n52); } else fn_00acf114(&o->n52, 0);
if (unlikely((sg.fl & 1) != 0)) fn_00ad9348(o);
if (unlikely((o->fl & 0x80) != 0)) { Ev_00ad2178 e = {0}; e.o = o; e.k = 128; e.ty = &o->ty; if (*e.ty == 10 || *e.ty == 11 || *e.ty == 6 || *e.ty == 7 || *e.ty == 17) o->a148 = (o->fl & 12542) | o->a148; if (unlikely((sg.fl & 1) != 0)) fn_00ad9340(o); t->md->v5(&e); return stub_fn_00ad20bc(t, o); }
push(t, o); fn_00adfe40(&t->m); fn_00adfcd8(&t->s); fn_00adfd88(&t->m); return o; }
// as ._Z10f_00ad2178P10T_00ad2178P11Op_00ad2178 00ad2178
