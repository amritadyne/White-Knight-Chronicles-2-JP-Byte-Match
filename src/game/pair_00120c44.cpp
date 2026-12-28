#include "wkc2.h"
struct P { u8 k; char q[3]; u32 v; }; struct L { u32 z[10]; int a; u32 v; u32 n; const char* s; u32 y[2]; }; struct S { char p[20392]; char m[780]; char o[22188]; u8 st; }; extern "C" { u32 fn_00bc2f00(const char*); int fn_0105af08(void*, int); void fn_0105af28(void*); int fn_00bc5470(L*, void*); } extern "C" static void __attribute__((noinline)) stub_0011d378(S* p0) { __asm__ volatile ("" : : "r"(p0)); }

extern "C" {
extern "C" int fn_00120c44(S* s, const char* t, P* p) { if (s->st != 1) return 0; if (!t) return 0; u32 n = fn_00bc2f00(t); if (!n) return 0; L l; l.s = t; l.n = n + 1; l.v = p->v; switch (p->k) { case 0: l.a = 0; break; case 1: l.a = 1; break; default: l.a = 0; break; } if (fn_0105af08(s->m, 0)) return 0; stub_0011d378(s); if (fn_00bc5470(&l, s->o)) { fn_0105af28(s->m); return 0; } fn_0105af28(s->m); return 1; }
}
