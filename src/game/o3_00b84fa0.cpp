extern "C" void stub_any();
#include "wkc2.h"
extern "C" void stub_any();
void f_00b84fa0(u8* p) { u8* r = p; int y = 0; for (;;) { for (int x = 0; x < 8; x++) for (int k = 0; k < 4; k++) { u8 t = r[64 + x * 4 + k]; r[64 + x * 4 + k] = r[32 + x * 4 + k]; r[32 + x * 4 + k] = t; } y += 2; if (y == 16) break; r += 128; } }
// as ._Z10f_00b84fa0Ph 00b84fa0
