#include "wkc2.h"
struct E { u32* p; u32 o; void* get() { return (void*)(*p + o); } }; struct L { E* e; int n; }; struct S { char p[52]; L l; }; extern "C" void fn_00936d4c(void*, float); 
extern "C" void fn_0093cef8(S* s, float x) { L* l = &s->l; for (int i = 0; i < l->n; i++) { E* e = &l->e[i]; fn_00936d4c((void*)(*e->p + e->o), x); } }
