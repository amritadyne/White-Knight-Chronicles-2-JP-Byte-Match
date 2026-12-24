extern "C" void stub_any();
#include "wkc2.h"
struct E { u32 a, b; bool u; }; extern E g[] __asm__("lbl_G");
static inline int ff(int* o) { for (int i = 0; i < 15; i++) { if (!g[i].u) { g[i].u = true; g[i].a = 0; g[i].b = 0; *o = i; return 0; } } return -1; }
int f(int* o, u32 z) { return ff(o); }
// as ._Z1fPij 00b88598
