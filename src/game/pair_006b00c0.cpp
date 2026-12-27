#include "wkc2.h"
#include "wkc2.h"
struct E { char a[80]; char b[16]; char c[16]; }; struct S { char p0[528]; s16 n; char p1[12686]; E e[8]; };
extern "C" { char* fn_00bc31f0(char*, const char*); int fn_0007ae60(char*, const char*, int); }
extern "C" void fn_006b00c0(S* s, const char* a, const char* b, const char* c) { E* e = &s->e[s->n]; fn_00bc31f0(e->b, a); fn_0007ae60(e->c, b, 32); fn_00bc31f0(e->a, c); s->n++; }
