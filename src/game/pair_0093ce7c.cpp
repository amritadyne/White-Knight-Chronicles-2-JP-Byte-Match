#include "wkc2.h"
struct H { char** p; int o; char* get() { return *p + o; } }; struct L { H* e; int n; }; struct S { char p[52]; L l; }; extern "C" void fn_00936d14(void*);
extern "C" void fn_0093ce7c(S* s) { L* l = &s->l; for (int i = 0; i < l->n; i++) fn_00936d14(l->e[i].get()); }
