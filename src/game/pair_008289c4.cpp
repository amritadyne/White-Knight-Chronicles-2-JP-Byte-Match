#include "wkc2.h"
extern "C" void fn_00bc8370(void*, void*, void*, int, u16, u16);
extern "C" void fn_008289c4(void* a, void* b, void* c, int k0) { s16 k = k0; int x = 128, y = 128; if (!a) return; if (k != -1) { x = (s16)(k % 8) * 32; y = k / 8 * 32; } fn_00bc8370(a, b, c, 0, x, y); }
