#include "wkc2.h"
struct N { char p[84]; N* nx; }; struct G { char p[292]; N* h; }; extern "C" G* g_00a0b4e4_0; extern "C" static N* __attribute__((noinline)) stub_00a0b4ac(void* p0) { N* r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }

extern "C" {
extern "C" int fn_00a0b4e4(void* s) { N* n = stub_00a0b4ac(s); if (n) { if (n == g_00a0b4e4_0->h) { g_00a0b4e4_0->h = n->nx; } else { for (N* p = g_00a0b4e4_0->h; p; p = p->nx) if (n == p->nx) { p->nx = n->nx; break; } } n->nx = 0; } return 0; }
}
