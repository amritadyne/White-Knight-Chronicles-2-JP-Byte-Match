#include "wkc2.h"
struct N { int z; N* n; }; struct S { char p[4272]; N* n; };extern "C" { static u8 __attribute__((noinline)) stub_009a8900(N* p0, void* p1) { u8 r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; } } 
extern "C" N* fn_009a892c(S* s, void* k) { for (N* n = s->n; n; n = n->n) if (stub_009a8900(n, k)) return n; return 0; }
