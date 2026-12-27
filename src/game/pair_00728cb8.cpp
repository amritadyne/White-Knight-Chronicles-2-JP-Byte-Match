#include "wkc2.h"
struct E { int a[450]; }; struct X { char p[16]; E e[4]; }; struct Q { char p[8]; X x; }; struct S { char p0[36]; void* p; }; extern "C" Q* fn_006ab998(void*);
extern "C" E fn_00728cb8(S* s, s16 i) { return fn_006ab998(s->p)->x.e[i]; }
