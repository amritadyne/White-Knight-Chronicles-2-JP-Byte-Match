#include "wkc2.h"
struct E { int a; char p[104]; int k; char n[8]; }; struct Q { char p[284]; void* h; }; struct BB { u32 z[2]; Q* q; }; struct GG { char p[108]; BB* r; }; extern "C" { extern GG* g_005499e0_0; E* fn_003f49ac(void*); }
extern "C" {
extern "C" int fn_005499e0(u32 i) { void* h = g_005499e0_0->r->q->h; if (!h || i > 15) return 0; E* e = fn_003f49ac(h); if (!e) return 0; e += i; if (e->a < 0) return e->k; return 0; }
}
