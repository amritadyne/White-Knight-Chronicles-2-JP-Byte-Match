#include "wkc2.h"
struct W { char p[404]; void* h; }; struct E { u8 k; char p[23]; }; struct S { char p[464]; int n; char q[72]; E e[8]; }; extern "C" { u32 fn_00048e64(W*, int, int); void fn_0004ec18(W*, void*, u32, int, u32); } extern "C" static void __attribute__((noinline)) stub_006795b4(S* p0) { __asm__ volatile ("" : : "r"(p0)); }

extern "C" {
extern "C" void fn_00679b54(S* s, W* w) { if (!w) return; void* h = w->h; stub_006795b4(s); for (int i = 0; i < s->n; i++) { u32 c = s->e[i].k ? 0x7f7f7fff : 0xdcd7d2ff; fn_0004ec18(w, h, fn_00048e64(w, 209, 200) + i, 0, c); } }
}
