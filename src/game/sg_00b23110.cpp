#include "wkc2.h"
u32 f_00b23110(int a, int b) { switch (b) { case 1: switch (a) { case 1: return 2; case 2: return 1; case 3: return 0; case 4: return 2; case 5: return 3; } break; case 3: switch (a) { case 1: return 1; case 2: return 0; } break; case 8: switch (a) { case 1: return 0; case 2: return 1; case 3: return 2; case 4: return 3; case 5: return 4; } break; case 10: switch (a) { case 3: return 0; case 4: return 1; case 5: return 2; case 6: return 0; } break; } return -1; }
// as ._Z10f_00b23110ii 00b23110
