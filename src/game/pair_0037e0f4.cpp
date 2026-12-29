#include "wkc2.h"
struct S; struct E { u32 k0; }; struct T3 { char p[36]; u8 b36; }; struct GX { char p[508]; void* k508; }; struct GG { GX* k0; }; extern GG* g_014fae3c; struct E32 { u32 k0, k4; E* k8; E* k12; E* k16; E* k20; u32 z[2]; };
struct S { char p[356]; E32* k356; char q[20]; u32 k380; };
extern "C" static void __attribute__((noinline)) stub_0037ce94(S* p0, u32 p1) { __asm__ volatile ("" : : "r"(p0), "r"(p1)); }
extern "C" static T3* __attribute__((noinline)) stub_0037a60c(S* p0, u32 p1) { T3* r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; }
extern "C" void fn_003340b0(void*, int);
extern "C" int fn_0037e0f4(S* s, void*, E* e) { if (!e) return 0; void* m = 0; GX* g = g_014fae3c->k0; if (g) m = g->k508; bool f = false; switch (e->k0) { case 123003: case 120013: if (m) fn_003340b0(m, 1); break; case 120014: if (m) fn_003340b0(m, 2); break; case 136002: { T3* x = stub_0037a60c(s, 123002); if (x && x->b36) f = true; break; } case 120001: if (m) fn_003340b0(m, 0); break; case 136001: { T3* x = stub_0037a60c(s, 123001); if (x && x->b36) f = true; break; } } E32* p = s->k356; if (p && s->k380 && !f) { for (u32 i = 0; i <= s->k380; i++, p++) if (p->k8 == e || p->k12 == e || p->k16 == e || p->k20 == e) stub_0037ce94(s, p->k4); } return 1; }
