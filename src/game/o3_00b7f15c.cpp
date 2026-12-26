extern "C" void stub_any();
// the function starts at 12 mod 16 in the original file
__asm__(".text\n\tnop\n\tnop\n\tnop\n");
#include "wkc2.h"
#include "wkc2.h"
extern "C" void stub_any();
extern "C" { int fn_0105af08(void*, unsigned long long); int fn_0105af28(void*); void* fn_00c61740(void*, const char*); void* fn_00c6d290(void*, int); void* fn_00c6c998(void*, u32); void* fn_00c6b7a8(void*); }
extern char co[] __asm__("lbl_01552ac0");
struct Mx_00b7f15c { u32 x[6]; inline int lk() { int r = fn_0105af08(this, 0); if (r != 0) fn_00c6b7a8(fn_00c6d290(fn_00c61740(co, "[mx] (error) sys_lwmutex_lock() failed in mutex_lock(), ret val = "), r)); return r; } inline void ul() { if (fn_0105af28(this) != 0) fn_00c6b7a8(fn_00c61740(co, "[mx] (error) sys_lwmutex_unlock() failed in mutex_unlock()")); } };
static inline int sc1(u64 a0, int k) { register u64 p0 __asm__("3") = a0; register u64 n __asm__("11") = k; __asm__ volatile ("sc" : "+r"(p0), "+r"(n) : : "r0", "r4", "r5", "r6", "r7", "r8", "r9", "r10", "r12", "lr", "ctr", "xer", "cr0", "cr1", "cr5", "cr6", "cr7", "memory"); return p0; }
struct Ct_00b7f15c { u32* beg; u32* end; u32* cur; int (*cb)(Ct_00b7f15c*, u32); };
struct Gt_00b7f15c { char z0[664]; u32 w664; char z1[2240-668]; Mx_00b7f15c m; char z2[5]; bool b2269; char z3[18]; bool b2288; }; Gt_00b7f15c g __asm__("lbl_01551208");
extern Ct_00b7f15c* gc __asm__("lbl_015502b0");
extern "C" { u32 fn_01058d68(); u32* fn_0105ad88(u32); void fn_00bce240(Ct_00b7f15c*); void fn_00bce120(Ct_00b7f15c*, u8, u32); void fn_00bce250(Ct_00b7f15c*, u8, u32); void fn_00bce260(Ct_00b7f15c*, u8); void fn_00ae33f8(Ct_00b7f15c*); }
struct C_00b7f15c { char z[28]; u32 w28; u32 z32[3]; u32 w44, w48; bool b52; };
static inline void m1(Ct_00b7f15c* c, u32 a, u32 b) { volatile u32* p = c->cur; p[0] = a; p[1] = b; c->cur = (u32*)p + 2; }
static inline void m4(Ct_00b7f15c* c, u32 a, u32 b) { c->cur[0] = a; c->cur[1] = b; c->cur += 2; }
static inline void be(Ct_00b7f15c** cc, u32 i, u32 v) { Ct_00b7f15c* c = *cc; if (c->cur + 4 > c->end) { if (c->cb(c, 4) != 0) return; } m1(c, 0x41d6c, i << 4); m1(c, 0x41d70, (v & 0xff00ff00) | ((v >> 16) & 0xff) | ((v & 0xff) << 16)); }
void f_00b7f15c(C_00b7f15c* c) { for (;;) { u32* r = fn_0105ad88(71); if (!(c->w44 > *r)) break; g.w664 = fn_01058d68(); sc1(30, 141); } for (int i = 0; i < 2000000; i++) { g.m.lk(); bool b = g.b2288; g.m.ul(); if (!b) break; sc1(30, 141); } if (g.b2269) { fn_00bce240(gc); fn_00bce120(gc, 73, 0); fn_00bce250(gc, 73, 1); } else fn_00bce240(gc); fn_00bce260(gc, c->w28); be(&gc, 71, ++c->w44); fn_00ae33f8(gc); if (!c->b52) { be(&gc, 72, ++c->w48); fn_00ae33f8(gc); c->b52 = 1; } c->w28 = (c->w28 + 1) & 1; }
// as ._Z10f_00b7f15cP10C_00b7f15c 00b7f15c
