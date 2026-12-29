#include "wkc2.h"
struct K156; struct GG { char p[156]; K156* k156; }; extern GG* g_014fae3c; struct M { char p[308]; u32 k308; }; struct E { char p[56]; u64 q56; u64 q64; E* k72; u32 k76; }; struct S { u32 k0; E* k4; };
extern "C" M* fn_00bca5a0(K156*, u32);
struct L { int k0; E* k4; u64 f:1, z:63; };
extern "C" static void __attribute__((noinline)) stub_009614e8(S* p0, L* p1) { __asm__ volatile ("" : : "r"(p0), "r"(p1)); }
extern "C" int fn_009615d0(S* s) { K156* k = g_014fae3c->k156; for (E* e = s->k4; e; e = e->k72) { M* m = fn_00bca5a0(k, e->k76); if (m) { e->q56 = e->q64; if (m->k308 != e->q64) { for (u64 i = 0; i != 31; i++) { bool a = (m->k308 & (1 << i)) != 0; bool b = (e->q64 & (1 << i)) != 0; if (b != a) { L l; l.k0 = i; l.k4 = e; l.f = a; stub_009614e8(s, &l); } } e->q64 = m->k308; } } } return 1; }
