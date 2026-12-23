extern "C" void stub_any();
#include "wkc2.h"
void f_00b84f38(u32 k, u32 w, u32 h, u32* o) { switch (k) { case 131: *o = w * 2 * h; break; case 134: *o = ((w + 3) / 4) * 8 * ((h + 3) / 4); break; case 135: case 136: *o = ((w + 3) / 4) * 16 * ((h + 3) / 4); break; } }
// as ._Z10f_00b84f38jjjPj 00b84f38
