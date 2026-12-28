#include "wkc2.h"
struct E { int id; char p[724]; }; struct Q { char p[288]; E e[40]; }; extern "C" struct G { char p[156]; Q* q; }* g_00960eb8_0; extern "C" static void __attribute__((noinline)) stub_00960de4(void* p0, u32 p1, short p2) { __asm__ volatile ("" : : "r"(p0), "r"(p1), "r"(p2)); }

extern "C" {
extern "C" int fn_00960eb8(void* s) { Q* q = g_00960eb8_0->q; for (s64 i = 0; i < 40; i++) { E* e = &q->e[i]; if (e && e->id) stub_00960de4(s, e->id, i); } return 1; }
}
