#include "wkc2.h"
#include "wkc2.h"
struct E { u16 k; u16 z; }; extern const E g_011b6f78[]; struct C2 { char z[270]; s16 k; }; struct B2 { char z[4180]; C2* c; }; struct S { char p0[36]; B2* b; };
extern "C" { static void __attribute__((noinline)) stub_0061a230(S* p0, void* p1, void* p2, u8 p3, s16 p4, void* p5) { __asm__ volatile ("" : : "r"(p0), "r"(p1), "r"(p2), "r"(p3), "r"(p4), "r"(p5)); } }
extern "C" { static void __attribute__((noinline)) stub_0061a84c(S* p0, void* p1, void* p2, u8 p3, s16 p4) { __asm__ volatile ("" : : "r"(p0), "r"(p1), "r"(p2), "r"(p3), "r"(p4)); } }
extern "C" void fn_0061b278(S* s, void* a, void* b, u8 c, s16 d, void* e) { if (g_011b6f78[s->b->c->k].k == 14) stub_0061a230(s, a, b, c, d, e); else stub_0061a84c(s, a, b, c, d); }
