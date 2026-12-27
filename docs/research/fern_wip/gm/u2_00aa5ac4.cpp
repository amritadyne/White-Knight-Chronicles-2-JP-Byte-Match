#include "wkc2.h"
static const char* __attribute__((noinline)) stub_00aa5934(const char*, char*) { const char* r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
int f(const char* s) { char b[1024]; int n = 0; for (;;) { s = stub_00aa5934(s, b); if (!*s && !b[0]) break; n++; } return n; }
// as ._Z1fPKc 00aa5ac4
