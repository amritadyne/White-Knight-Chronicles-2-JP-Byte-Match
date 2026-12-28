#include "wkc2.h"
extern "C" { char* strcpy(char*, const char*); void* memcpy(void*, const void*, u32); }
int f(char* d) { if (!d) return -21; strcpy(d, "200912101400"); return 0; }
// as ._Z1fPc 00a5a8ac
