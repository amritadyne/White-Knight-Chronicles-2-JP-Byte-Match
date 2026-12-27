#include "wkc2.h"
extern "C" { static void __attribute__((noinline)) stub_00239b30(void* p0, void* p1, u8 p2) { __asm__ volatile ("" : : "r"(p0), "r"(p1), "r"(p2)); } } struct E { char q[596]; void* p; char r[128]; }; struct G { char p[288]; E e[40]; }; extern G* g_0023d7b8_0;
extern "C" void fn_0023d7b8(u16 i, void* p, u8 x) { G* g = g_0023d7b8_0; if (!g) return; if (i > 39) return; E* e = &g->e[i]; if (!p) p = e->p; stub_00239b30(e, p, x); }
