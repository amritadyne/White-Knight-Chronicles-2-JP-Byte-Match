#include "wkc2.h"
extern "C" { static bool __attribute__((noinline)) stub_001cfc84(void* p0, u32 p1, int p2) { bool r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1), "r"(p2)); return r; } } struct E { int a, b; u32 v; int c, d; }; struct H { E* e; E* at(u16 i) { return e ? &e[i] : 0; } E* at2(u16 i) { if (!e) return 0; return &e[i]; } }; struct S { char p[1000]; H* h; };
extern "C" bool fn_001d0500(S* s, u16 i) { H* h = s->h; E* e = h->e ? &h->e[i] : 0; return stub_001cfc84(s, e->v, 0); }
