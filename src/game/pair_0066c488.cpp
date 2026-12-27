#include "wkc2.h"
static inline bool id(bool b) { return b; }
extern "C" extern "C" { static int __attribute__((noinline)) stub_0066c478(void* p0) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; } }struct S { char p[126]; u16 k; }; extern "C" int fn_0066c488(S* s) { int r = stub_0066c478(s); if (s->k) return 1; return !id(r != 0); }
