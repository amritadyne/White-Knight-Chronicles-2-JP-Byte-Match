#include "wkc2.h"
extern "C" struct E { int a; u16 b; }; struct T { E e[40]; }; extern T* g_00189f6c_0; extern "C" void fn_00189f6c(u32 i) { if (i >= 40) return; g_00189f6c_0->e[(u16)i].a = 0; g_00189f6c_0->e[(u16)i].b = 0; }
