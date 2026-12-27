#include "wkc2.h"
struct T { u32 v[96]; u8 c[100]; void st(u32 i, u32 x, u8 y) { v[(u16)i] = x; c[i] = y; } }; struct S { char p[208]; T a, b; };
extern "C" void fn_0083b0c0(S* s, u32 i, u32 v, u8 c, int f) { if (i > 95) return; T* t = f ? &s->b : &s->a; t->st(i, v, c); }
