extern "C" void stub_any();
#include "wkc2.h"
struct T_00d7d810 { int z[13]; u32 a[32]; };
extern "C" void fn_00d7d810(T_00d7d810* p, u32 a, u32 b) { for (int i = 0; i < 32; i++) { u32 m = 1 << i; bool y = (b & m) != 0; bool x = (a & m) != 0; if (x) p->a[i] &= ~b; if (y) p->a[i] &= ~a; } }
// as .fn_00d7d810 00d7d810
