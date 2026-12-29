#include "wkc2.h"
struct D { char p[404]; u32 w; char q4[3600]; }; struct NN { u32 z; void* k; }; struct PX; struct S { char p[272]; D d; int k4280, k4284; PX* k4288; int k4292; char q[1752]; u64 b0 : 1; u64 x1 : 6; u64 b7 : 1; u64 x2 : 56; }; extern "C" { NN* fn_00bc8a10(D*, int); void fn_00bc80e0(D*, void*, int); void fn_00929cb0(PX*, D*); }
extern "C" static void __attribute__((noinline)) stub_00928418(S* p0) { __asm__ volatile ("" : : "r"(p0)); }
extern "C" static void __attribute__((noinline)) stub_00927e7c(S* p0) { __asm__ volatile ("" : : "r"(p0)); }
extern "C" int fn_009285ac(S* s) { if (!s->k4284) return 1; if (s->k4280 != 2) return 0; bool o = s->b7; if (!o) s->b0 = 0; stub_00928418(s); stub_00927e7c(s); s->b7 = o; D* d = &s->d; NN* n = fn_00bc8a10(d, s->k4292); if (n && n->k) fn_00bc80e0(d, n->k, 1); if (s->k4288) fn_00929cb0(s->k4288, d); s->k4284 = 0; return 1; }
