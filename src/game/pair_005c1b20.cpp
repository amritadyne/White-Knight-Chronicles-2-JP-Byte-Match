#include "wkc2.h"
struct A { char p[2]; u8 bits; }; struct S { A* a; }; struct G { char p[20]; u32 id[5]; };  G g_005c1b20_0; static bool __attribute__((noinline)) stub_005c09c0(S* s, u8 k) { bool r; __asm__ volatile ("" : "=r"(r) : "r"(s), "r"(k)); return r; }
extern "C" { int fn_00425f88(int, void*); int fn_005c1b20(S* s, void* id, int t) { int r = fn_00425f88(t, id); if (r >= 0) { if (stub_005c09c0(s, r)) return r; void* p = g_005c1b20_0.id; for (int i = 0; i < 5; i++) { if (((int)s->a->bits >> i) & 1) { r++; if (*(int*)p == (int)id) return r; } p = (char*)p + 4; } } return -1; } }
