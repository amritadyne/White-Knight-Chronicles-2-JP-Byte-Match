#include "wkc2.h"
extern "C" char* strcpy(char*, const char*); struct S5 { char c[5]; };
int f(int a, int b, int c, char** o) { switch (c) { case 0: __builtin_memcpy(*o, "user", 5); return 0; case 1: case 7: case 8: **o = 0; return 0; case 2: case 3: case 4: return 4; } return 0; }
// as ._Z1fiiiPPc 00a7c82c
