#include "wkc2.h"
struct Q { char p[856760]; u64 a : 57, f : 1, b : 2, g : 1, c : 3; }; struct G { char p0[128]; Q* q; }; struct S { char p0[20]; int* p; }; extern G* g_0013c488_0; extern "C" void fn_000fe5b0(void*);
extern "C" void fn_0013c488(S* s) { Q* q = g_0013c488_0->q; bool b = *s->p != 0; q->f = b; if (b) fn_000fe5b0(q); else q->g = 0; }
