#include "wkc2.h"
extern "C" { static void __attribute__((noinline)) stub_00a14768(int p0) { __asm__ volatile ("" : : "r"(p0)); } } struct E { int h; int z[2]; }; static struct { char p[108]; E e[256]; int n; } t; extern "C" void fn_00a166b0();
extern "C" void fn_00a15088() { for (int i = 0; i < 256; i++) { int h = t.e[i].h; if (h != -1 && h != -257) stub_00a14768(h); } fn_00a166b0(); t.n = 0; }
