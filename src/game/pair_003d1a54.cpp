#include "wkc2.h"
#include "wkc2.h"
struct E { int z[2]; u32 a, b; char p[44]; s16 c; u16 x; u16 d; char r[14]; };
extern "C" { static E* __attribute__((noinline)) stub_003d1624(void* p0, u32 p1, u32 p2) { E* r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1), "r"(p2)); return r; } }
extern "C" u32 fn_003d1a54(void* s, u32 a, u32 b, s16 c, u16 d) { u32 n = 0; E* e = stub_003d1624(s, a, b); if (e) { for (; e->a == a && e->b == b; e++) { if (e->c != c) continue; if (e->d == d) n++; } } return n; }
