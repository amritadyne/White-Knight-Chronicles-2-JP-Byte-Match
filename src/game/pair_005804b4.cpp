#include "wkc2.h"
struct Pr { u32 k0; u32 k4; u16 k8, k10; u8 k12, k13, k14; u8 z; u32 k16; u8 k20; char q[3]; Pr() __asm__("fn_00c2e114"); };
struct W { u32 k0; u32 k4; }; struct T4 { u32 k0; u32 k4; struct A** k8; struct U* k12; }; struct S { u32 k0; T4* k4; u32 k8, k12; W* k16; char p[8]; struct Z* k28; struct { char p[8]; u16 k8; }* k32; };
extern "C" u16 fn_00559934(Z*);
extern "C" u32 fn_0055e574(A*);
extern "C" bool fn_00559300(Z*);
extern "C" void fn_00563cc0(u32*, A*, u16, Pr*, int, int);
extern "C" static void __attribute__((noinline)) stub_0057fe94(u32* p0, u32 p1, struct U* p2, A** p3, Pr* p4) { __asm__ volatile ("" : : "r"(p0), "r"(p1), "r"(p2), "r"(p3), "r"(p4)); }
extern "C" u8 fn_0057704c(U*);
extern "C" void fn_005804b4(S* s) { T4* t = s->k4; Z* z = s->k28; W* w = s->k16; A** ap = t->k8; u32 b = t->k4; U* u = t->k12; struct Z3 { char p[8]; u16 k8; }* y = (struct Z3*)s->k32; A* a = *ap; u16 id = fn_00559934(z); u32 v = w->k4; u32 h2[2]; u32 h4[4]; Pr p; p.k0 = 0xF845EAE1; p.k4 = fn_0055e574(a); p.k8 = id; y->k8 = 0; p.k10 = id; p.k12 = fn_0057704c(u); p.k14 |= 1; p.k20 = v; if (fn_00559300(z)) { fn_00563cc0(h4, a, id, &p, 0, 1); } else { stub_0057fe94(h2, b, u, ap, &p); } }
