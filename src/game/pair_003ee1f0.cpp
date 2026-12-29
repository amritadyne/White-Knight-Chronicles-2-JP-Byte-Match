#include "wkc2.h"
struct W1 { char p[108]; struct T3* k108; char q[16]; struct D8* k128; }; struct T3 { u32 a, b; struct T1* k8; }; extern W1* g_014a54b8;
struct T1 { char p[76]; struct M* k76; }; struct E { char p[38]; u8 k38; bool i1() { return k38 == 1; } }; struct S { char p[22]; u16 k22; };
extern "C" E* fn_00467954(M*, u32, int);
extern "C" static u8 __attribute__((noinline)) stub_003e79f4(S* p0, int p1, int p2, int p3, int p4, u32* p5, u32* p6, int p7) { u8 r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1), "r"(p2), "r"(p3), "r"(p4), "r"(p5), "r"(p6), "r"(p7)); return r; }
extern "C" u32 fn_003ee1f0(S* s) { u32 n = s->k22; T3* t = g_014a54b8->k108; if (!t) return 0; T1* u = t->k8; if (!u) return 0; M* m = u->k76; if (!m) return 0; u16 r = 0; int k = n; for (int i = 0; i < n; i++) { u32 a = 0, b = 0; if (stub_003e79f4(s, 32, 0, 0, i, &a, &b, 0)) { E* e = fn_00467954(m, a, 1); if (e && e->k38 == 1) r++; } } return r; }
