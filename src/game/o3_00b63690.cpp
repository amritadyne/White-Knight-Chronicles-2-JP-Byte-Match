extern "C" void stub_any();
#include "wkc2.h"
struct T_00b63690 { u32 n; u32 off; };
int f_00b63690(void* o, T_00b63690* t, u32 i) { const T_00b63690& t_r = *t; if (i < t_r.n) { u32 a = i * 16 + (u32)t; return *(u8*)(a + t_r.off) != 0; } return 0; }
// as ._Z10f_00b63690PvP10T_00b63690j 00b63690
