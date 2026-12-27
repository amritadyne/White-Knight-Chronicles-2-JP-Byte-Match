extern "C" void stub_any();
#include "wkc2.h"
extern const char* const tab[] __asm__("lbl_01354994");
void f_00ac77d4(s64 x, float* o, const char** u) { float f = (float)x; bool n = false; if (f < 0.0f) { n = true; f = -f; } int i = 0; for (; f >= 1024.0f && i < 8; i++) f *= 1.0f / 1024.0f; if (n) f = -f; *o = f; *u = tab[i]; }
// as ._Z10f_00ac77d4xPfPPKc 00ac77d4
