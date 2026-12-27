#include "wkc2.h"
static inline bool id(bool b) { return b; }
extern "C" extern "C" { static void __attribute__((noinline)) stub_001549c8(void* p0) { __asm__ volatile ("" : : "r"(p0)); } }extern "C" int fn_01059f68(void*); struct S { char p[768]; int e; }; extern "C" int fn_00154a5c(S* s, int k) { if (k) stub_001549c8(s); s->e = fn_01059f68(s); return !id(s->e != 0); }
