#include "wkc2.h"
#include "wkc2.h"
struct S { char z[25536]; u32* l; u16 n; };
extern "C" { static u8 __attribute__((noinline)) stub_0001bc64(S* p0, int p1, int p2) { u8 r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1), "r"(p2)); return r; } }
extern "C" u8 fn_0001be74(S* s, u32 k, int c) { if (!s->l) return stub_0001bc64(s, 0, 0); for (u16 i = 0; i < s->n; i++) if (s->l[i] == k) { int j = i; return stub_0001bc64(s, j, c); } return 0; }
