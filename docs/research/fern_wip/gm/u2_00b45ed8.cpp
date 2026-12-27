#include "wkc2.h"
struct Cb { int x[2]; u32* p; void w(u32 a, u32 b) { p[0] = a; p[1] = b; p += 2; } void w3(u8 a, s8 b, u8 d) { p[0] = a; p += 3; p[1] = b; p[2] = d; }  };
struct S { u8 y; int v4; s8 v; int z; }; struct T; union Hv { int v; signed char b[4]; u16 s; };
void f(T* t, Cb* c, s8 i, Hv* k) { S* z = (S*)t + i; z += 21; if (k->v == z->v4) return; z->v4 = k->v; c->w(((i & 255) * 32 + 6676) | 0x40000, (k->s | 0x2000) | ((k->b[2] << 16) & 0xff0000) | (u8)k->b[3] << 24); }
// as ._Z1fP1TP2CbjP2Hv 00b45ed8
