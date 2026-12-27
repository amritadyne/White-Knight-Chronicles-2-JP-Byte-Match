#include "wkc2.h"
#include "wkc2.h"
struct P { int a; }; struct E { char z[48]; P* p; u16 a, b; char z1[24]; }; struct S { int z[2]; u8 on; int z1[2]; int i; E* e; int z2[2]; int j; E* f; E* cur() { return on ? &f[j] : &e[i]; } }; extern S* g_014faad8;
extern "C" int fn_0044950c() { E* e = g_014faad8->cur(); if (e->p && !e->b && e->a && e->p->a) e->b = 1; S* s = g_014faad8; if (s->on) s->j++; else s->i++; return 1; }
