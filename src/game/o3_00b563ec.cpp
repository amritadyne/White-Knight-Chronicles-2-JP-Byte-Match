extern "C" void stub_any();
#include "wkc2.h"
extern "C" void fn_00b7a418(void*, u32, u32, u32);
struct T_00b563ec { int x; void* p; };
void f_00b563ec(T_00b563ec* t, u32 i, float a, u32 b, u32 c, u32 d) { fn_00b7a418(t->p, i, 11, (u16)(int)(a * 256.0f) & 0x1fff); fn_00b7a418(t->p, i, 12, b); fn_00b7a418(t->p, i, 13, c); fn_00b7a418(t->p, i, 14, d); }
// as ._Z10f_00b563ecP10T_00b563ecjfjjj 00b563ec
