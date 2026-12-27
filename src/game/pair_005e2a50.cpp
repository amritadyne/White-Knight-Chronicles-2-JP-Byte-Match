#include "wkc2.h"
struct P { char p[4124]; void* a; void* b; }; struct S { char q[36]; P* p; char r[196]; int k; }; extern "C" void* fn_0063c000(void*); extern "C" void* fn_0064cbc8(void*); 
extern "C" void* fn_005e2a50(S* s) { switch (s->k) { case 1: { void* p = s->p->a; if (p) return fn_0063c000(p); break; } case 4: { void* p = s->p->b; if (p) return fn_0064cbc8(p); break; } } return 0; }
