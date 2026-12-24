extern "C" void stub_any();
#include "wkc2.h"
struct Cb { int x[2]; u32* p; void w(u32 a, u32 b) { p[0] = a; p[1] = b; p += 2; } void w3(u32 a, u32 b, u32 d) { p[0] = a; p[1] = b; p[2] = d; p += 3; }  };
struct St { int x[7]; u32 v; int y[10]; u16 h; void a(Cb* c, u32 v) { if (this->v == v) return; this->v = v; u32 r = v >> 3 & 1; if (v & 4) r |= 0x100; if (v & 2) r |= 0x10000; if (v & 1) r |= 0x1000000; c->w(0x40324, r); } void b(Cb* c, u32 h) { if (this->h == h) return; this->h = h; c->w(0x40370, h); } }; struct T { int x[30]; St s; }; struct K { int x[2]; u32 v; }; struct X { int x[2]; char* q; };
void f(T* t, K* k, X* x) { St& s = t->s; Cb* c = (Cb*)(x->q + 8); u32 v = k->v; u32 hi = v & 0xfff0; u32 lo = v & 15; s.a(c, lo); s.b(c, hi); }
// as ._Z1fP1TP1KP1X 00b46630
