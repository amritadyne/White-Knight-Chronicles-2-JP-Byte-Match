#include "wkc2.h"
struct WW; struct W { char z[404]; void* v; }; struct S { int z; };   
 
extern "C" {

static float __attribute__((noinline)) stub_009ae650(S* p0, int p1) { float r; __asm__ volatile ("" : "=f"(r) : "r"(p0), "r"(p1)); return r; }
extern "C" float fn_009ae740(S* s) { return float((((((((((((stub_009ae650(s, 1) + stub_009ae650(s, 1)) + stub_009ae650(s, 1)) + stub_009ae650(s, 1)) + stub_009ae650(s, 1)) + stub_009ae650(s, 1)) + stub_009ae650(s, 1)) + stub_009ae650(s, 1)) + stub_009ae650(s, 1)) + stub_009ae650(s, 1)) + stub_009ae650(s, 1)) + stub_009ae650(s, 1)) - 6.0f); }
}
