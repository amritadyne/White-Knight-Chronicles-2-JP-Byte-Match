#include "wkc2.h"
struct T { const char* n; }; struct S { char p[272]; int a; char q[4004]; int m; char r[60]; void* h; }; extern "C" T* fn_00033138(void*, void*, int); extern "C" void fn_007fc2b0(void*, void*, const char*);
extern "C" void fn_007e6b00(S* s, void* k) { void* h = s->h; if (h) { T* t = fn_00033138(&s->m, k, 1); const char* n = ""; if (t && t->n) n = t->n; fn_007fc2b0(h, &s->a, n); } }
