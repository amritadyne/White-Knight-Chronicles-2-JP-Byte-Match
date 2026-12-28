// flags: -O2
#include "wkc2.h"
struct Cb_00b45e64 { int x[2]; u32* p; void w(u32 a, u32 b) { p[0] = a; p[1] = b; p += 2; } void w3(u8 a, s8 b, u8 d) { p[0] = a; p += 3; p[1] = b; p[2] = d; }  };
struct S_00b45e64 { u8 y; int v4; int v8; int z; }; struct T_00b45e64; union Hv_00b45e64 { int v; signed char b[4]; u16 s; };
static inline u32 pk(u8 a, u8 b, u8 c, u8 d) { return a; }
void f_00b45e64(T_00b45e64* t, Cb_00b45e64* c, s8 i, Hv_00b45e64* k) { S_00b45e64* z = (S_00b45e64*)t + i; z += 21; if (k->v == z->v8) return; z->v8 = k->v; c->w(((i & 255) * 32 + 6664) | 0x40000, (k->b[0] & 0xff) | ((k->b[2] << 16) & 0xff0000) | ((k->b[1] << 8) & 0xff00) | ((k->b[3] << 12) & 0xff000)); }
