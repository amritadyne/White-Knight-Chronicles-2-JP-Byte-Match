#include "wkc2.h"
struct E { int a[146]; }; struct Q { char p[16]; E e[4]; }; struct S { char p0[36]; void* p; }; extern "C" Q* fn_006ab988(void*);
extern "C" E fn_00710044(S* s, s16 i) { return fn_006ab988(s->p)->e[i]; }
