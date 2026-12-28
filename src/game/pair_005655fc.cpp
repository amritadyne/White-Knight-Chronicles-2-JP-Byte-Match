#include "wkc2.h"
struct It { u32 t[4]; }; struct O { char p[24]; u8 k; }; struct S { char p[24]; void* q; }; extern "C" { void fn_005c5238(It*); O* fn_0057765c(void*, It*); u8 fn_005c0f34(void*); bool fn_005c1574(void*, void*); } extern "C" static int __attribute__((noinline)) stub_00561f94(S* p0) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }
extern "C" static void* __attribute__((noinline)) stub_00561f58(S* p0, u32 p1) { void* r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; }

extern "C" {
extern "C" void* fn_005655fc(S* s) { void* q = s->q; It l; fn_005c5238(&l); O* o = fn_0057765c(q, &l); if (!o) return 0; int n = stub_00561f94(s); for (int i = 0; i != n; i++) { void* p = stub_00561f58(s, i); if (o->k == fn_005c0f34(p) && fn_005c1574(p, q)) return p; } return 0; }
}
