#include "wkc2.h"
extern "C" int fn_00bcb570(const char*, char**, int);
extern "C" { static char* __attribute__((noinline)) stub_00aa82f4(const char*, char*, int, const char*) { char* r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; } }
char* f_00aa874c(const char* s, int* o, int d) { char b[32]; char* r = stub_00aa82f4(s, b, 32, ","); if (o) { if (b[0]) d = fn_00bcb570(b, 0, 10); *o = d; } return r; }
// as ._Z10f_00aa874cPKcPii 00aa874c
