#include "wkc2.h"
extern "C" { static u32 __attribute__((noinline)) stub_00198640(void* p0) { u32 r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; } } struct E { char p[160]; }; struct A { E* e; u32 n; E* at(u32 i) { if (!e || i >= n) return 0; return &e[i]; } }; struct S { char p[40]; A a; };
extern "C" E* fn_001986f8(S* s) { u32 i = stub_00198640(s); return s->a.at(i); }
