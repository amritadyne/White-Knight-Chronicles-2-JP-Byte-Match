#include "wkc2.h"
struct S { char p[112]; u32 f; u32 v; }; extern "C" static u32 __attribute__((noinline)) stub_0002f9b8(S* p0) { u32 r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }

extern "C" {
extern "C" u32 fn_00030418(S* s) { if (s->f) { u32 a = s->v; if (a >= stub_0002f9b8(s)) return a; } return stub_0002f9b8(s); }
}
