#include "wkc2.h"
struct E { char p[24]; u8 id; char q[3]; }; struct P { char p[17972]; E e[4]; }; struct S { P* p; };extern "C" static int __attribute__((noinline)) stub_00571254(void* p0) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }

extern "C" {
extern "C" u32 fn_0057125c(S* s, int k) { P* p = s->p; u32 n = stub_00571254(s); for (int i = 0; i < n; i++) { E* e = &p->e[i]; if (e->id == (u8)k) return (u32)((e)); } return (u32)((0)); }
}
