#include "wkc2.h"
struct S { float a, b, c, d; u8 q[5]; bool on; }; extern "C" static bool __attribute__((noinline)) stub_00156b58(S* p0) { bool r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }

extern "C" {
extern "C" void fn_00156cc8(S* s, float f) { if (stub_00156b58(s)) { s->b += f; if (s->a <= s->b) { s->c = s->d; if (s->on) { s->a = 0.33333334f; s->on = false; } s->b = s->a; } } }
}
