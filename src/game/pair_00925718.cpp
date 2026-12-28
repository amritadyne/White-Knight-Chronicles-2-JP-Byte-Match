#include "wkc2.h"
inline bool Bx(u8 v) { return v; } struct O { u32 z[2]; void (*f)(void*); }; struct B1 { u8 a:1; u8 b:7; bool on() const { return Bx(a); } }; struct GG { char p[10296]; int k; char q[512]; bool a, b; }; struct S { char p[36]; GG* g; }; struct X { char p[4424]; struct { u64 z:24; u64 a:1; u64 y:39; bool on() const { return Bx(a); } } f; }; struct G { char p[192]; X* x; }; extern "C" extern G* g_00925718_0; extern "C" static O* __attribute__((noinline)) stub_00925360(S* p0, int p1) { O* r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; }

extern "C" {
extern "C" int fn_00925718(S* s, int a, int b, void* p) { O* o = stub_00925360(s, s->g->k); if (o->f) o->f(p); GG* g = s->g; if (g->a) { if (g_00925718_0->x->f.on()) return 5; g->a = false; return 0; } return g->b ? 5 : 1; }
}
