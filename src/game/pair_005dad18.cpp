#include "wkc2.h"
struct R { char p[112]; float a; char q[8]; float b; }; struct N { u32 z[2]; R* r; }; struct S { char p[2326]; short k; }; extern "C" static N* __attribute__((noinline)) stub_005dace4(S* p0, int p1) { N* r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; }
extern "C" static bool __attribute__((noinline)) stub_005dabd0(S* p0, float p1, float p2, float p3) { bool r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "f"(p1), "f"(p2), "f"(p3)); return r; }

extern "C" {
extern "C" bool fn_005dad18(S* s, float t) { N* n = stub_005dace4(s, s->k); if (!n || !n->r) return false; R* r = n->r; float lo = r->a; float hi = r->b; float x = hi; if (lo > hi) { x = lo; lo = hi; } return stub_005dabd0(s, lo, x, t); }
}
