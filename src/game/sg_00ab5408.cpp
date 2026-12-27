#include "wkc2.h"
extern "C" u32 fn_00bc8710(const char*);
extern "C" { static void __attribute__((noinline)) stub_00ab53a8(char*, const char*, int) { __asm__ volatile ("" : : : "memory"); } }
void f_00ab5408(char* d, const char* a, const char* b, const char* c, const char* e) { d[0] = 0; if (a) stub_00ab53a8(d, a, 512); if (b) stub_00ab53a8(d, b, 512); if (c) { if (d[0]) { char x = d[fn_00bc8710(d) - 1]; if (x != 47 && x != 92 && x != 58) { char* q = d + fn_00bc8710(d); q[0] = 47; q[1] = 0; } } stub_00ab53a8(d, c, 512); } if (e) stub_00ab53a8(d, e, 512); }
// as ._Z10f_00ab5408PcPKcS1_S1_S1_ 00ab5408
