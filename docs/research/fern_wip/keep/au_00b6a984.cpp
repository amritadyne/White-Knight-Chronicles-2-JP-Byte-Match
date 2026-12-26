extern "C" void stub_any();
#include "wkc2.h"
extern "C" void fn_00ae99c8(void*, long long);
struct T { char x[40]; u8 b; };
void f(T* t, long long v) { if ((u32)v != t->b) { fn_00ae99c8(t, v); t->b = v; } }
// as ._Z1fP1Tx 00b6a984
