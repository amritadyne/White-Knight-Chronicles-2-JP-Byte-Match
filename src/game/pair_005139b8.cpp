#include "wkc2.h"
struct B { u32 t[12]; }; struct M { char p[380]; void* m; }; struct S { char p[88]; B b; bool on; }; extern "C" const B* fn_001a8b1c(void*); extern "C" static M* __attribute__((noinline)) stub_0051387c(S* p0) { M* r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }
 inline void cp(B* d, const B* s) { __builtin_memcpy(d, s, 48); }
extern "C" {
extern "C" void fn_005139b8(S* s) { if (!s->on) { void* m = stub_0051387c(s)->m; if (m) { cp(&s->b, fn_001a8b1c(m)); s->on = 1; } } }
}
