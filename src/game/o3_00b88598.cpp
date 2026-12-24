extern "C" void stub_any();
#include "wkc2.h"
struct E_00b88598 { u32 a, b; bool u; }; extern E_00b88598 g[] __asm__("lbl_G");
static inline int ff(int* o) { for (int i = 0; i < 15; i++) { if (!g[i].u) { g[i].u = true; g[i].a = 0; g[i].b = 0; *o = i; return 0; } } return -1; }
int f_00b88598(int* o, u32 z) { return ff(o); }
// as ._Z10f_00b88598Pij 00b88598
