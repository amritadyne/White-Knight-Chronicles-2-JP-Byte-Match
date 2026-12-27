#include "wkc2.h"
struct E { virtual void v0(); virtual void v1(); virtual void v2(); virtual void f(); void* r; u8 k; }; struct S { char q[68]; void* p; }; extern "C" void fn_00bcd390(void*, void*, int); 
extern "C" void* fn_0099dd54(S* s, E* e) { void* p = s->p; void* r = 0; if (e) { bool k = e->k == 1; r = e->r; if (!k) { e->f(); fn_00bcd390(p, e, 0); } } return r; }
