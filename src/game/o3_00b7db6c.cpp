extern "C" void stub_any();
#include "wkc2.h"
#include "wkc2.h"
extern "C" void stub_any();
static inline int sc1(u64 a0, int k) { register u64 p0 __asm__("3") = a0; register u64 n __asm__("11") = k; __asm__ volatile ("sc" : "+r"(p0), "+r"(n) : : "r0", "r4", "r5", "r6", "r7", "r8", "r9", "r10", "r12", "lr", "ctr", "xer", "cr0", "cr1", "cr5", "cr6", "cr7", "memory"); return p0; }
extern "C" { void* fn_00c61740(void*, const char*); void* fn_00c6d290(void*, int); void* fn_00c6b7a8(void*); int fn_0105af08(void*, u64); int fn_0105af28(void*); }
extern char co[] __asm__("lbl_01552ac0");
#define ASS(e, fl, ln) fn_00c61740(fn_00c6d290(fn_00c61740(fn_00c61740(fn_00c61740(fn_00c61740(fn_00c61740(fn_00c61740(fn_00c61740(co, "************Debug assertion Failure************\n"), "Equation [ "), e " ]\n"), "File [ "), fl), " ]\n"), "Line [ "), ln), " ]\n")
struct Pl_00b7db6c { u32 z[73]; };
struct Gt_00b7db6c { u32 z0[20]; Pl_00b7db6c p80, p372; char z1[2269-664]; bool b2269; }; Gt_00b7db6c g __asm__("lbl_01551208");
struct Ct_00b7db6c; extern Ct_00b7db6c* gc __asm__("lbl_015502b0");
struct X_00b7db6c { u32* p; u32 v; };
struct C_00b7db6c { char z[28]; u32 w28; u32 z32[2]; u32 w40, w44, w48; bool b52, b53, b54; char z55[448-55]; X_00b7db6c* a448[2]; int i456; X_00b7db6c* a460[2]; int i468; char z472[816-472]; u32 m[6]; };
extern "C" { static __attribute__((noinline)) int stub_fn_00b7c5fc(C_00b7db6c* a0) { int r; __asm__("" : "=r"(r) : "r"(a0)); stub_any(); return r; } }

extern "C" { u32* fn_0105ad88(u32); void fn_00bce240(Ct_00b7db6c*); void fn_00bce120(Ct_00b7db6c*, u8, u32); void fn_00bce250(Ct_00b7db6c*, u8, u32); void fn_00bce260(Ct_00b7db6c*, u8); void fn_00ae33f8(Ct_00b7db6c*); void fn_00bce100(Ct_00b7db6c*, u8); void fn_00bce230(Ct_00b7db6c*, u32); void fn_00b8a050(Pl_00b7db6c*, u32); void fn_00b898f4(Pl_00b7db6c*); void fn_00bcdf70(Ct_00b7db6c*, u8, u32); int fn_0105ab48(Ct_00b7db6c*, u8); }
static inline u32 rd(u32 i) { return *fn_0105ad88(i); }
static inline u32* lp(u32 i) { return fn_0105ad88(i); }
static inline u32 rdv(u32 i) { return *(volatile u32*)fn_0105ad88(i); }
static inline u32 rd8(u8 i) { u32* p = fn_0105ad88(i); return *p; }
static inline u32 rd9(u8 i) { volatile u32* p = fn_0105ad88(i); return *p; }
static inline u32 pk(u32 a, u32 b) { return (a << 8) | b; }
static inline u32 pk2(u32 b, u32 a) { return b | (a << 8); }
static inline u32 pk3(u32 a, u32 b) { u32 r = b; r |= a << 8; return r; }
void f_00b7db6c(C_00b7db6c* c, bool a) { fn_0105af08(c->m, 0); if (!c->b53) { ASS("m_bDrawing", "d:/project/PS3/lv5lib/level5_lib310/engine/build_mxlib/mxlib/source/mx_renderengine.cpp", 1406); for (;;) {} } if (a) { fn_00bce100(gc, (c->w40 & 1) == 0 ? 1 : 3); fn_00bce230(gc, 0); if (g.b2269) { u8 l = c->w28 + 66; fn_00bce120(gc, l, 0); fn_00bce250(gc, l, 1); } stub_fn_00b7c5fc(c); if (c->b54) for (;;) { volatile u32* r = fn_0105ad88(68); if (!(c->w40 > *r)) break; sc1(30, 141); } c->w40++; c->b54 = 1; fn_00ae33f8(gc); fn_00b8a050(&g.p80, 0); fn_00b898f4(&g.p80); fn_00b8a050(&g.p372, 0); fn_00b898f4(&g.p372); c->i456 = (c->i456 + 1) & 1; X_00b7db6c* x = c->a448[c->i456]; x->v = *x->p; c->i468 = (c->i468 + 1) & 1; X_00b7db6c* y = c->a460[c->i468]; y->v = *y->p; fn_00bcdf70(gc, 68, c->w40); if (g.b2269) { int q = fn_0105ab48(gc, c->w28); while (q == (int)0x802100ff) { sc1(30, 141); q = fn_0105ab48(gc, c->w28); } fn_00bcdf70(gc, 65, pk(c->w28, q)); fn_00ae33f8(gc); } else { fn_00bce240(gc); fn_00bce260(gc, c->w28); fn_00ae33f8(gc); } c->w28 = (c->w28 + 1) & 1; } c->b53 = 0; fn_0105af28(c->m); }
// as ._Z10f_00b7db6cP10C_00b7db6cb 00b7db6c
