#include "wkc2.h"
enum R { Z, A, B, C, D };
extern "C" R fn_00280da0(u32 k) { switch (k) { case 0: return A; case 1: return B; case 2: return C; default: return k == 3 ? D : Z; } }
