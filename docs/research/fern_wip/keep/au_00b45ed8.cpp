extern "C" void stub_any();
#include "wkc2.h"
struct Cb { int x[2]; u32* p; void w(u32 a, u32 b) { p[0] = a; p[1] = b; p += 2; } void w3(u32 a, u32 b, u32 d) { p[0] = a; p[1] = b; p[2] = d; p += 3; }  };
struct S { int y; int v4; int v; int z; }; struct T; union Hv { int v; signed char b[4]; u16 s; };
void f(T* t, Cb* c, u32 i, Hv* k) { S* z = (S*)t + i; z += 21; if (z->v4 == k->v) return; z->v4 = k->v; c->w(((i & 255) * 32 + 6676) | 0x40000, (k->s | 0x2000) | (u8)k->b[2] << 16 | (u8)k->b[3] << 24); }
// as ._Z1fP1TP2CbjP2Hv 00b45ed8
