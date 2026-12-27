#include "wkc2.h"
extern "C" struct E { int a; u16 b; }; struct T { E e[40]; }; extern T* g_00189f48_0; extern "C" void fn_00189f48(u32 i, int a, u16 b) { if (i >= 40) return; g_00189f48_0->e[(u16)i].a = a; g_00189f48_0->e[(u16)i].b = b; }
