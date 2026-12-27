#include "wkc2.h"
int f(const char* s) { for (; *s; s++) if (*s == '*' || *s == '?') return 1; return 0; }
// as ._Z1fPKc 00aa4a60
