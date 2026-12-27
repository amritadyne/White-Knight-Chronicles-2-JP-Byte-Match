extern "C" void stub_any();
#include "wkc2.h"
enum En { E0 = 0, E16 = 16, E80 = 80, E128 = 128, E144 = 144 };
En f_00b29fb0(int x) { switch (x) { case 1: return E128; case 2: return E80; case 3: return E16; case 4: return E144; } return E0; }
// as ._Z10f_00b29fb0i 00b29fb0
