extern "C" void stub_any();
#include "wkc2.h"
extern const signed char tab[] __asm__("lbl_011be150");
int f_00acee64(u64* o, const char* s) { o[1] = 0; o[0] = 0; for (int i = 0; i < 2; i++) { u64 v = 0; for (int j = 0; j < 16; j++) { s8 d = tab[(u8)*s++]; if (d < 0) return 0; v = (v << 4) | d; } o[i] = v; } return 1; }
// as ._Z10f_00acee64PyPKc 00acee64
