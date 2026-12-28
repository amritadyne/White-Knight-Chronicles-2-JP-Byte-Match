#include "wkc2.h"
struct E { u32 k; char p[3]; u8 id; char q[16]; }; struct B { char p[27352]; E e[64]; }; extern "C" static int __attribute__((noinline)) stub_005728f8(B** p0, u8 p1) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; }

extern "C" {
extern "C" u8 fn_00576f6c(B** s) { u8 id = 0; E* e = (*s)->e; u32 mx = e->k; for (u32 i = 0; i < 64; i++, e++) { if (mx <= e->k) { mx = e->k; id = e->id; } } do { id++; if (!id) id = 1; } while (stub_005728f8(s, id)); return id; }
}
