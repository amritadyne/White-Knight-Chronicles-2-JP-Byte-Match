extern "C" void stub_any();
#include "wkc2.h"
extern "C" int fn_00b7a418(u32, u32, int, u32);
struct T { int a; u32 h; };
void f(T* t, u32 id, float r, float g, float b, float a) { fn_00b7a418(t->h, id, 15, (u8)(int)(a * 255.0f) << 24 | (u8)(int)(r * 255.0f) << 16 | (u8)(int)(g * 255.0f) << 8 | (u8)(int)(b * 255.0f)); }
// as ._Z1fP1Tjffff 00b56570
