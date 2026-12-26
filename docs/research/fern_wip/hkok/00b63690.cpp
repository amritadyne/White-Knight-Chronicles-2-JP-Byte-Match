extern "C" void stub_any();
#include "wkc2.h"
struct T { u32 n; u32 off; };
int f(void* o, T* t, u32 i) { const T& t_r = *t; if (i < t_r.n) { u32 a = i * 16 + (u32)t; return *(u8*)(a + t_r.off) != 0; } return 0; }
// as ._Z1fPvP1Tj 00b63690
