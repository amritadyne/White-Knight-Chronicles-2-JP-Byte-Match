extern "C" void stub_any();
#include "wkc2.h"
extern "C" void fn_00b7a418(void*, u32, u32, u32);
struct T { int x; void* p; };
void f(T* t, u32 i, float a, float b, u32 c) { fn_00b7a418(t->p, i, 2, (u16)(int)(a * 16.0f) & 0xfff); fn_00b7a418(t->p, i, 3, (u16)(int)(b * 16.0f) & 0xfff); fn_00b7a418(t->p, i, 4, c); }
// as ._Z1fP1Tjffj 00b56b98
