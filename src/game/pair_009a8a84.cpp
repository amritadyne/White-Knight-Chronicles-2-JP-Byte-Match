#include "wkc2.h"
struct M { void* k0; char p[8]; struct L* k12; }; struct L { u32 z; L* k4; }; struct E { M* k0; u32 z; u16 h8; }; struct PL { u32 a; }; struct S { char p[4112]; PL k4112; }; extern "C" { int fn_00bcd390(PL*, void*, int); void fn_0099f4d0(M*); }
extern "C" static void __attribute__((noinline)) stub_009a8d58(S* p0, L* p1) { __asm__ volatile ("" : : "r"(p0), "r"(p1)); }
extern "C" static void __attribute__((noinline)) stub_009a88e4(E* p0) { __asm__ volatile ("" : : "r"(p0)); }
extern "C" int fn_009a8a84(S* s, E* e) { if (!e || !e->k0) return 0; M* m = e->k0; L* l = m->k12; while (l) { L* nx = l->k4; stub_009a8d58(s, l); l = nx; } if (e->h8) return 0; PL* p = &s->k4112; if (m->k0) fn_00bcd390(p, m->k0, 0); fn_0099f4d0(m); fn_00bcd390(p, m, 0); stub_009a88e4(e); fn_00bcd390(p, e, 0); return 1; }
