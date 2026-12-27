#include "wkc2.h"
static inline bool id(bool b) { return b; }
static inline int no(bool b) { return b ? 0 : 1; }
#define NO(x) (id(x) ? 0 : 1)
extern "C" extern "C" { static u8 __attribute__((noinline)) stub_0078a198(void* p0) { u8 r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; } }extern "C" { static u8 __attribute__((noinline)) stub_0078a1dc(void* p0) { u8 r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; } }struct S { char p[39282]; bool on; }; extern "C" int fn_0078a298(S* s) { if (!s->on) return 0; if (!stub_0078a198(s)) return 0; return NO(stub_0078a1dc(s) == 0); }
