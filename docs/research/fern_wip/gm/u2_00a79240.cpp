#include "wkc2.h"
extern "C" { int fn_00a79834(int); int* fn_00bcdd20(); void fn_00a7995c(const u32*); void fn_00a79998(u32*); double fn_00a79920(int); }
void f(int e) { if (e & 0x18000000) e |= 0x2000000; fn_00a79834(e); if (e & 0x24000000) *fn_00bcdd20() = 0x8001001b; else if (e & 0x18000000) *fn_00bcdd20() = 0x8001001c; }
// as ._Z1fi 00a79240
