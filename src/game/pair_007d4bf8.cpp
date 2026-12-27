#include "wkc2.h"
struct T { char p[408]; void* r; }; struct S { char p[44]; int k; }; extern "C" void fn_00053060(void*, void*, u32); extern "C" void fn_0004dfc8(void*, void*, int, int, int); 
extern "C" void fn_007d4bf8(S* s, T* t) { if (t) { void* r = t->r; fn_00053060(t, r, s->k); fn_0004dfc8(t, r, 37, 1, 0); fn_0004dfc8(t, r, 47, 1, 0); } }
