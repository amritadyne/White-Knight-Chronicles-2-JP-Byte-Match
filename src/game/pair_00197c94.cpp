#include "wkc2.h"
struct E { char p[160]; }; extern "C" void fn_0018af00(E*); extern "C" void fn_00085244(void*); struct V { E* p; int n; int a, b; void clear() { if (p && n) { E* e = p; for (int i = n; i != 0; i--, e++) fn_0018af00(e); } p = 0; n = 0; a = 0; b = 0; } }; struct S { int z[2]; u8 f; char q[31]; V v; };
extern "C" void fn_00197c94(S* s) { s->f = 0; s->v.clear(); fn_00085244(s); }
