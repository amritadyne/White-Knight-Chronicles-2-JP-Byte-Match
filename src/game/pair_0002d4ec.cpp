#include "wkc2.h"
struct H { H* p; H* n; u32 sz; u32 y; }; struct S { char p[40]; H* h; u32 y; u32 used; int cnt; }; extern "C" void fn_00bc2f30(void*, int, u32); extern "C" static void __attribute__((noinline)) stub_0002d370(H* p0) { __asm__ volatile ("" : : "r"(p0)); }
extern "C" static void __attribute__((noinline)) stub_0002d330(H* p0) { __asm__ volatile ("" : : "r"(p0)); }

extern "C" {
extern "C" int fn_0002d4ec(S* s, char* p, int k) { H* h = (H*)(p - 16); if (!p || !h) return 0; if (s->h == h) s->h = h->n; stub_0002d370(h); u32 z = h->sz; if (k) fn_00bc2f30(p, 0, z); s->used -= z + 16; stub_0002d330(h); s->cnt--; return 1; }
}
