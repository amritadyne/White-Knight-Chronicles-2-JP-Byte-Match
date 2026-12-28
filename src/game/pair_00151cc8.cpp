#include "wkc2.h"
struct S { u64 f; char p[240]; volatile int st; }; extern "C" static void __attribute__((noinline)) stub_00151ba8(S* p0) { __asm__ volatile ("" : : "r"(p0)); }
extern "C" static void __attribute__((noinline)) stub_001513c0(S* p0) { __asm__ volatile ("" : : "r"(p0)); }

extern "C" {
extern "C" void fn_00151cc8(S* s) { stub_00151ba8(s); if (s->st == 4 || s->st == 5 || s->st == 6 || s->st == 7 || s->st == 8 || s->st == 9) s->f |= 0x0004000000000000ULL; else stub_001513c0(s); }
}
