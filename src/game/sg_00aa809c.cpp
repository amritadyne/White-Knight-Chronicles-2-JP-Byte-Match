#include "wkc2.h"
extern "C" int fn_00bc97a0(const char*, const char*);
int f_00aa809c(char** t, const char* s, int d) { for (int i = 0; t[i]; i++) if (fn_00bc97a0(t[i], s) == 0) return i; return d; }
// as ._Z10f_00aa809cPPcPKci 00aa809c
