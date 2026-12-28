#include "wkc2.h"
struct D { u32 z[3]; int k; }; struct H { D** p; }; struct S { char p[96]; H h[24]; u8 n; }; extern "C" bool fn_00be8a08(const H*) __attribute__((pure)); extern "C" static void __attribute__((noinline)) stub_00202310(S* p0, u32 p1) { __asm__ volatile ("" : : "r"(p0), "r"(p1)); }

extern "C" {
extern "C" void fn_002026f4(S* s, int k) { for (u32 i = 0; i < s->n; i++) if (fn_00be8a08(&s->h[i]) && (*s->h[i].p)->k == k) stub_00202310(s, i); }
}
