#include "wkc2.h"
struct W { int z; int a[6]; u8 b[6]; }; struct T { char p[856768]; W w; }; struct G { char p[128]; T* t; }; extern G* g_00140c84_0; struct S { int z[3]; int k; };
extern "C" void fn_00140c84(S* s, u8* o) { T* t = g_00140c84_0->t; int k = s->k; for (int i = 0; i < 6; i++) if (t->w.a[i] == k) { t->w.b[i] = 1; break; } *o = 1; }
