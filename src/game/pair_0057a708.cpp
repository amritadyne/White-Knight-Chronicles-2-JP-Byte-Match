#include "wkc2.h"
extern "C" void* fn_00bc2f30(void*, int, u32);
struct P { char p[8]; u16 k8; char q[10]; }; struct V { float a, b, c; }; struct S { u32 k0; struct X* k4; char p[128]; V k136[16]; }; extern "C" u32 fn_000769b4(struct Hs*, const char*, int, int, int, int); extern struct Hs g_011aff30;
extern "C" const char* fn_005b00e0(X*);
extern "C" P* fn_005b0234(X*);
extern "C" u32 fn_005afc08(X*);
extern "C" static void __attribute__((noinline)) stub_0057a40c(S* p0, int p1, int p2) { __asm__ volatile ("" : : "r"(p0), "r"(p1), "r"(p2)); }
static inline u32 cn(X* x) { return fn_005afc08(x); } extern "C" void fn_0057a708(S* s, X* x) { fn_00bc2f30(s, 0, 328); if (!x) return; u32 h = fn_000769b4(&g_011aff30, fn_005b00e0(x), 0, -1, 0, 0); s->k4 = x; s->k0 = h; P* p = fn_005b0234(x); V* v = s->k136; u32 n; for (u32 i = 0; n = fn_005afc08(x), i < n; i++, p++, v++) v->a = p->k8; stub_0057a40c(s, 0, 0); }
