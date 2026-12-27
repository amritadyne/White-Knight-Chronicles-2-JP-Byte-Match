#include "wkc2.h"
struct S { char q[832]; u32 n; void* p; }; extern "C" void* fn_00bc3440(u32, int); extern "C" { static void __attribute__((noinline)) stub_001a0640(S* p0) { __asm__ volatile ("" : : "r"(p0)); } } 
extern "C" void* fn_001a0698(S* s, u32 n) { void* r = s->p; if (!r || s->n < n) { stub_001a0640(s); r = 0; void* p = fn_00bc3440(n * 4, 16); s->p = p; if (p) { s->n = n; r = p; } else s->n = 0; } return r; }
