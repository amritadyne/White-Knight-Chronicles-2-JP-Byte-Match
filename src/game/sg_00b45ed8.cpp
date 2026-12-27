#include "wkc2.h"
struct Cb_00b45ed8 { int x[2]; u32* p; void w(u32 a, u32 b) { p[0] = a; p[1] = b; p += 2; } void w3(u8 a, s8 b, u8 d) { p[0] = a; p += 3; p[1] = b; p[2] = d; }  };
struct S_00b45ed8 { u8 y; int v4; s8 v; int z; }; struct T_00b45ed8; union Hv_00b45ed8 { int v; signed char b[4]; u16 s; };
void f_00b45ed8(T_00b45ed8* t, Cb_00b45ed8* c, s8 i, Hv_00b45ed8* k) { S_00b45ed8* z = (S_00b45ed8*)t + i; z += 21; if (k->v == z->v4) return; z->v4 = k->v; c->w(((i & 255) * 32 + 6676) | 0x40000, (k->s | 0x2000) | ((k->b[2] << 16) & 0xff0000) | (u8)k->b[3] << 24); }
// as ._Z10f_00b45ed8P10T_00b45ed8P11Cb_00b45ed8aP11Hv_00b45ed8 00b45ed8
