#include "wkc2.h"
struct Y; struct N { char p[404]; Y* k404; };
struct S; struct O { char p[8]; u32 k8; char q[8]; u32 k20; };
extern "C" u32 fn_00048e64(N*, u32, u32);
extern "C" void fn_0004fbe4(N*, Y*, u32, float, float, int);
extern "C" u8 fn_0004fff4(N*, Y*, u32);
extern "C" O* fn_0004eb20(N*, Y*, u32, int);
extern "C" float fn_000446b8(O*);
extern "C" s16 fn_0004f9f4(N*, Y*, int, int);
extern "C" void fn_0004f8b0(N*, Y*, u32, int, int);
extern "C" static void __attribute__((noinline)) stub_00689408(S* p0, N* p1, Y* p2, u16 p3, u16 p4) { __asm__ volatile ("" : : "r"(p0), "r"(p1), "r"(p2), "r"(p3), "r"(p4)); }
extern "C" static void __attribute__((noinline)) stub_006892d8(S* p0, N* p1, Y* p2) { __asm__ volatile ("" : : "r"(p0), "r"(p1), "r"(p2)); }
extern "C" static void __attribute__((noinline)) stub_00689a0c(S* p0, N* p1, Y* p2, u16 p3, u16 p4, u16 p5) { __asm__ volatile ("" : : "r"(p0), "r"(p1), "r"(p2), "r"(p3), "r"(p4), "r"(p5)); }
extern "C" static void __attribute__((noinline)) stub_006891bc(S* p0, N* p1, Y* p2, s16 p3, s16 p4, u8 p5) { __asm__ volatile ("" : : "r"(p0), "r"(p1), "r"(p2), "r"(p3), "r"(p4), "r"(p5)); }
struct S { char p[120]; u16 h120, h122; s16 h124, h126; u8 b128, b129; u16 h130, h132, h134; u32 k136, k140; };
extern "C" void fn_00689b80(S* s, N* n) { if (n) { Y* y = n->k404; u32 v = fn_00048e64(n, 151, 0); O* o = fn_0004eb20(n, y, v, 0); if (o) { o->k8 = s->k140; o->k20 = (o->k20 & 7) | 0x80001000; float f = fn_000446b8(o); s16 x = fn_0004f9f4(n, y, 151, 0); fn_0004f8b0(n, y, v, 0, 48); f += x; s->h120 = (int)f; } stub_00689408(s, n, y, s->h120, s->h122); if (s->b129) stub_006892d8(s, n, y); else stub_006891bc(s, n, y, s->h124, s->h126, s->b128); stub_00689a0c(s, n, y, s->h130, s->h132, s->h134); } }
