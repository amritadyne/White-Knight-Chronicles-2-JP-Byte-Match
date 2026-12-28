#include "wkc2.h"
struct E { u32 h:31; bool f:1; char p[2684]; }; struct X { char p[632600]; E e[20]; }; extern "C" struct G { char p[128]; X* x; }* g_007bf418_0;
extern "C" {
extern "C" static inline E* get(short i) { E* e = g_007bf418_0->x->e; return e ? e + i : 0; } int fn_007bf418(void* s, short i) { E* e = get(i); return e && !e->f; }
}
