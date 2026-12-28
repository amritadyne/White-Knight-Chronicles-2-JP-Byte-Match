#include "wkc2.h"
struct AR { int t; u32 v; }; struct R { u8 b[6]; }; struct Q { char p[32]; R r[5]; }; struct GG { char p[508]; Q* q; }; extern "C" { extern GG g_00218cbc_0; const char* fn_00041bd0(AR*); u8 fn_00041b4c(AR*) __attribute__((pure)); } extern "C" static u32 __attribute__((noinline)) stub_00218b4c(const char* p0) { u32 r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }

extern "C" {
extern "C" int fn_00218cbc(AR* a, int n) { if (n > 1) { u32 i = stub_00218b4c(fn_00041bd0(a)); if (i <= 4) { a++; for (int j = 0; j < n - 1; j++) g_00218cbc_0.q->r[i].b[j] = fn_00041b4c(a++); return 1; } } return 0; }
}
