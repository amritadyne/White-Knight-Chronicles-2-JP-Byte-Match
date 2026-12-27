#include "wkc2.h"
#include "wkc2.h"
struct C { char z[20]; void* h; }; extern C* g_014fae3c;
struct E { int a, b, c; }; struct S { E e[8]; }; extern "C" { u8 fn_00bc5f30(void*, E*); void fn_00bc5ed0(void*, E*, int); }
extern "C" void fn_002af674(S* s) { void* h = g_014fae3c->h; for (s64 i = 0; i != 8; i++) { E* e = &s->e[i]; if (fn_00bc5f30(h, e)) { fn_00bc5ed0(h, e, 0); (s->e + i)->b = 0; s->e[i].a = 0;} } }
