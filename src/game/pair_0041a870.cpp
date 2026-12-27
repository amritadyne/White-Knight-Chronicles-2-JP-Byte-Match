#include "wkc2.h"
#include "wkc2.h"
struct Q { char p[296]; void* t; }; struct R { int a, b; Q* q; }; struct G { char p[108]; R* r; }; struct P { char z[8]; u8 k; }; struct O { virtual void v0(); virtual void v1(); virtual int v2(); virtual void v3(); virtual u32 id(); }; struct A { char p[22]; u16 n; char z[8]; int st; u16 cnt() { return n; } int c2() const { return n; } }; extern "C" { extern G* g_014a54b8; extern bool g_0152df47; O* fn_003e447c(A*, u16); P* fn_003ea758(O*); }
extern "C" { static void __attribute__((noinline)) stub_004181c8(u32 p0) { __asm__ volatile ("" : : "r"(p0)); } }
extern "C" int fn_0041a870(A* a) { if (!g_0152df47) return 0; R* r = g_014a54b8->r; if (!r) return 0; Q* q = r->q; if (!q) return 0; if (!q->t) return 0; if (!a) return 0; if (a->st == 3) return 0; for (u16 i = 0; i < a->cnt(); i++) { O* o = fn_003e447c(a, i); if (o) { P* p = fn_003ea758(o); if (p) { if (p->k >= 80 && p->k <= 83) stub_004181c8(o->id()); } } } return 1; }
