#include "wkc2.h"
struct L { int z; u32 n; }; struct S { char p[54760]; L l; char q[36740]; int n; }; extern "C" int* fn_00bce42c(void*, u32); 
extern "C" void fn_00010a50(S* s) { s->n = 0; L* l = &s->l; for (u32 i = 0; i < l->n; i++) { int* p = fn_00bce42c(l, i); s->n += *p; } }
