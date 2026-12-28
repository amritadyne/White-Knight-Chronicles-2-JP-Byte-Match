#include "wkc2.h"
struct S { char p[4372]; int st; int nx; char q[76]; void* c; }; extern "C" void fn_008111d0(void*); extern "C" static void __attribute__((noinline)) stub_0080da00(S* p0) { __asm__ volatile ("" : : "r"(p0)); }
extern "C" static void __attribute__((noinline)) stub_0080df68(S* p0) { __asm__ volatile ("" : : "r"(p0)); }
extern "C" static void __attribute__((noinline)) stub_0080d754(S* p0) { __asm__ volatile ("" : : "r"(p0)); }

extern "C" {
extern "C" int fn_0080e29c(S* s) { void* c = s->c; int t = s->st; if (t == 1) { stub_0080da00(s); return 1; } if (t == 2) { stub_0080df68(s); return 1; } if (t == 3) { stub_0080d754(s); return 1; } if (t == 4) { s->nx = t; s->st = 5; return 1; } if (t == 5 && c) { fn_008111d0(c); return 1; } return 1; }
}
