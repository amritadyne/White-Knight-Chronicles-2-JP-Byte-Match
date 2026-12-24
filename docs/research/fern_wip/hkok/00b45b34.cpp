extern "C" void stub_any();
#include "wkc2.h"
struct Cb { int x[2]; u32* p; void w(u32 a, u32 b) { p[0] = a; p[1] = b; p += 2; } void w3(u32 a, u32 b, u32 d) { p[0] = a; p[1] = b; p[2] = d; p += 3; }  };
union Hv { int v; u16 s; u8 b[4]; };
union Hs { u16 s; u8 b[2]; }; struct T { char x[48]; Hs v; };
void f(T* t, Cb* c, Hv* k) { if (t->v.s == k->s) return; t->v.s = k->s; c->w3(0x80308, k->b[0] | 512, k->b[1]); }
// as ._Z1fP1TP2CbP2Hv 00b45b34
