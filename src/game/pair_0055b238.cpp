#include "wkc2.h"
struct E { u32 v; u32 z[3]; }; struct M { char p[2940]; E* e; }; struct S { void* h; }; struct O { u32 v; }; extern "C" { M* fn_005a28fc(); void fn_005631d8(void*, u16, u8*, void*); } extern "C" static u32 __attribute__((noinline)) stub_00559934(S* p0) { u32 r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }

extern "C" {
extern "C" u32 fn_0055b238(S* s, O* o, void* c) { M* m = fn_005a28fc(); u8 b[208]; void* h = s->h; fn_005631d8(h, stub_00559934(s), b, c); u32 n = 0; for (int i = 0; i < 203; i++) if (b[i]) { o[n].v = m->e[i].v; n++; } return n; }
}
