#include "wkc2.h"
int f(const u8* a, const u8* b) { for (; (s8)*a; a++, b++) { if (!(s8)*b) return 0; if ((s8)*a != (s8)*b) return 0; } bool r = *b != 0; return !r; }
// as ._Z1fPKhS0_ 00aa4884
