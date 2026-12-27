#include "wkc2.h"
struct T { int z; int k; }; struct G { char p[176]; void* a; void* b; };
extern G* g_014fae3c; extern "C" void fn_0052544c(void*); extern "C" void fn_0051ec84(void*); 
extern "C" int fn_00526854(void* s, const T* t) { if (t->k == 851) { if (g_014fae3c->a) fn_0052544c(g_014fae3c->a); if (g_014fae3c->b) fn_0051ec84(g_014fae3c->b); } return 0; }
