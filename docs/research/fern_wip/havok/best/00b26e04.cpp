#include "wkc2.h"
extern "C" void stub_any();
extern "C" { static __attribute__((noinline)) void fn_00b26bd0(u32 a, u8 k, void* b, void* c) { __asm__ volatile ("" : : "r"(a), "r"(k), "r"(b), "r"(c) : "memory"); stub_any(); } }
struct T { u8 a, b, k; int x[3]; u32 o; }; struct X;
void f(T* t, char* a, X* x, u32 y) { char* p = a + t->o; switch (t->k) { case 5: fn_00b26bd0(y, 3, p, x); break; case 9: case 18: fn_00b26bd0(y, 2, p, x); break; case 12: case 17: fn_00b26bd0(y, 1, p, x); break; default: __asm__ volatile ("tw 31,1,1"); break; } }
// as ._Z1fP1TPcP1Xj 00b26e04
