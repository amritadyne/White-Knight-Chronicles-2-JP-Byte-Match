#include "wkc2.h"
struct D { u32 z[4]; u16 k; }; struct H { D* d; }; struct RR { H* h; }; struct S { char p[96]; RR r[24]; u8 n; }; extern "C" bool fn_00be8a08(void*); extern "C" static void __attribute__((noinline)) stub_00202310(S* p0, u32 p1) { __asm__ volatile ("" : : "r"(p0), "r"(p1)); }

extern "C" {
extern "C" int fn_00202600(S* s) { for (u32 i = 0, n = s->n; i < n; i++) if (fn_00be8a08(&s->r[i]) && s->r[i].h->d->k == 0) { stub_00202310(s, i); return 1; } return 0; }
}
