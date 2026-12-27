#include "wkc2.h"
#include "wkc2.h"
struct C { char z[20]; void* h; }; extern C* g_014fae3c;
struct S { u8 n; void* p[20]; }; extern "C" { void fn_00bc5ef0(void*, void*, int); void fn_00bc2f30(void*, int, u32); }
extern "C" void fn_00234188(S* s) { void* h = g_014fae3c->h; if (!h) return; for (u8 i = 0; i < s->n; i++) fn_00bc5ef0(h, s->p[i], 0); fn_00bc2f30(s->p, 0, 80); s->n = 0; }
