#include "wkc2.h"

extern "C" u32 fn_004713c8(u32 k) { int r; switch (k) { case 5: case 6: case 7: case 11: case 13: case 14: r = 12; break; case 1: case 2: case 15: r = 44; break; case 3: r = 20; break; default: r = 8; } return r & 0x3c; }
