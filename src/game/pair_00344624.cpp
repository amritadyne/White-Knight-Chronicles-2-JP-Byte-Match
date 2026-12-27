#include "wkc2.h"
struct A { int z[2]; }; struct S { A a, b; }; struct G { char p0[148]; void* p; }; extern G* g_00344624_0; extern "C" int fn_0003f9e4(void*); extern "C" void fn_00bc69d0(void*, s16, s16);
extern "C" void fn_00344624(S* s) { s16 a = fn_0003f9e4(s); s16 b = fn_0003f9e4(&s->b); if (a > 0) a--; fn_00bc69d0(g_00344624_0->p, (s16)a, (s16)b); }
