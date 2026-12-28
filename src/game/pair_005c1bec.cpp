#include "wkc2.h"
struct H { char p[2]; u8 f; }; struct S { H* h; }; extern "C" static u32 __attribute__((noinline)) stub_005c1998(S* p0, int p1, u32* p2) { u32 r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1), "r"(p2)); return r; }

extern "C" {
extern "C" u32 fn_005c1bec(S* s, int a, u32 k) { u32 t[8]; u32 n = stub_005c1998(s, a, t); if (n > (u32)k) return t[(int)k]; for (int i = 0; i < 5; i++) { if ((s->h->f >> i) & 1) n++; if (n == (u32)k) return t[(int)k]; } return 0; }
}
