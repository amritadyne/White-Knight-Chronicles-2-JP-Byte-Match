#include "wkc2.h"
extern "C" static void __attribute__((noinline)) stub_001242c0(void* p0, int p1, int p2, int p3) { __asm__ volatile ("" : : "r"(p0), "r"(p1), "r"(p2), "r"(p3)); }
extern "C" static void __attribute__((noinline)) stub_00124104(void* p0, int p1, int p2, int p3) { __asm__ volatile ("" : : "r"(p0), "r"(p1), "r"(p2), "r"(p3)); }
typedef void (*F)(void*); struct B { u8 on; char p[1031]; F f; s8 st; char p1[15]; }; struct L { char p[2012]; union { struct { u32 r : 30; u32 f1 : 1; u32 f0 : 1; }; u32 w; }; }; struct S { char p[17816]; B b[2]; char p1[1296]; L k21216; char p2[19756]; float k46988, k46992; char p3[364]; s8 b43360; };
extern "C" void fn_000f7d34(void*);
extern "C" int fn_00125398(S* s, float dt) { if (s->b43360 == 0) return 1; L* l = &s->k21216; fn_000f7d34(l); if (l->f1) { float d1 = dt; s->k46992 = d1 + s->k46992; s->k46988 += dt; if (s->k46992 > 25.0f) stub_00124104(s, 0, 0, 0); if (s->k46988 > 25.0f) stub_001242c0(s, 0, 0, 0); } else { s->k46988 = 0; s->k46992 = 0; } for (int i = 0; i < 2; i++) { if (s->b[i].on && s->b[i].st != -1) { s->b[i].f(&s->b[i].st); s->b[i].on = 0; } } return 1; }
