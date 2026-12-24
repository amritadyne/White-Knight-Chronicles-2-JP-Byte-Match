extern "C" void stub_any();
#include "wkc2.h"
struct Cb_00b46630 { int x[2]; u32* p; void w(u32 a, u32 b) { p[0] = a; p[1] = b; p += 2; } void w3(u32 a, u32 b, u32 d) { p[0] = a; p[1] = b; p[2] = d; p += 3; }  };
struct St_00b46630 { int x[7]; u32 v; int y[10]; u16 h; void a(Cb_00b46630* c, u32 v) { if (this->v == v) return; this->v = v; u32 r = v >> 3 & 1; if (v & 4) r |= 0x100; if (v & 2) r |= 0x10000; if (v & 1) r |= 0x1000000; c->w(0x40324, r); } void b(Cb_00b46630* c, u32 h) { if (this->h == h) return; this->h = h; c->w(0x40370, h); } }; struct T_00b46630 { int x[30]; St_00b46630 s; }; struct K_00b46630 { int x[2]; u32 v; }; struct X_00b46630 { int x[2]; char* q; };
void f_00b46630(T_00b46630* t, K_00b46630* k, X_00b46630* x) { St_00b46630& s = t->s; Cb_00b46630* c = (Cb_00b46630*)(x->q + 8); u32 v = k->v; u32 hi = v & 0xfff0; u32 lo = v & 15; s.a(c, lo); s.b(c, hi); }
// as ._Z10f_00b46630P10T_00b46630P10K_00b46630P10X_00b46630 00b46630
