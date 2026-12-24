extern "C" void stub_any();
#include "wkc2.h"
extern "C" int fn_00b7a418(u32, u32, int, u32);
struct T_00b56570 { int a; u32 h; };
void f_00b56570(T_00b56570* t, u32 id, float r, float g, float b, float a) { fn_00b7a418(t->h, id, 15, (u8)(int)(a * 255.0f) << 24 | (u8)(int)(r * 255.0f) << 16 | (u8)(int)(g * 255.0f) << 8 | (u8)(int)(b * 255.0f)); }
// as ._Z10f_00b56570P10T_00b56570jffff 00b56570
