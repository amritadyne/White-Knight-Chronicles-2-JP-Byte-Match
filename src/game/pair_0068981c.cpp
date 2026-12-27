#include "wkc2.h"
struct T { char p[404]; void* r; }; struct S { char p[144]; u8 f; }; extern "C" void fn_00053060(void*, void*, void*); extern "C" void* fn_00048e64(void*, int, int); 
extern "C" void fn_0068981c(S* s, T* t) { if (t) { void* r = t->r; if (s->f) fn_00053060(t, r, fn_00048e64(t, 148, 0)); } }
