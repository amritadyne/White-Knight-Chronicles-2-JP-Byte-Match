#include "wkc2.h"
extern "C" static int __attribute__((noinline)) stub_00386370(void* p0) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }
struct S { char p[384]; char m[3078]; bool f; };
extern "C" {
extern "C" u8 fn_00386e24(S* s, int b, u8* o) { *o = s->f; if (!*o) stub_00386370(s->m); return *o; }
}
