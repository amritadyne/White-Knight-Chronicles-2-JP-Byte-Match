#include "wkc2.h"
struct K { int a[2]; }; struct L { K k; int m; u16 h; u16 h2; u8 f; char p[11]; u32 n; char q[24]; }; struct S { void* a; void* b; s16 k; }; extern "C" u8 fn_00570dec(void*, u32); extern "C" void fn_00562b3c(void*, void*, void*, int); extern "C" { static u16 __attribute__((noinline)) stub_00559934(S* p0) { u16 r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; } } 
extern "C" void fn_0055b114(S* s, u8 f) { if (fn_00570dec(s->b, s->k) != f) { L l; l.h = 16; l.n = stub_00559934(s); l.f = f; fn_00562b3c(&l.k, s->a, &l.m, 1); } }
