#include "wkc2.h"
extern "C" void* memcpy(void*, const void*, unsigned int);
struct T { int a[26]; }; struct E { T t; char p[360]; }; struct K { char p[29656]; E e[4]; }; struct S { K* k; };
extern "C" void fn_0057676c(S* s, int i, const T* p) { s->k->e[i].t = *p; }
