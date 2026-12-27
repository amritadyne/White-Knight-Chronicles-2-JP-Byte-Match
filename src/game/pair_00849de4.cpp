#include "wkc2.h"
extern "C" int fn_00bc8af0(void*, void*, int); extern char g_00849de4_0[]; extern char g_00849de4_1[]; extern char g_00849de4_2[]; typedef void* __attribute__((may_alias)) vptr_t; struct B_ { void* f_0; u8 f_4; char p[30]; u8 f_23; }; static inline void k_(B_* a0) { *(vptr_t*)a0 = (void*)(g_00849de4_2); fn_00bc8af0(&a0->f_4, g_00849de4_1, 32); a0->f_23 = 0; }
extern "C" { static void __attribute__((noinline)) stub_008498b0(void* p0) { __asm__ volatile ("" : : "r"(p0)); } }
extern "C" struct A_ : B_ { char q[176]; u32 a[16]; char z[28]; u32 b0 : 1, b1 : 15, b2 : 16; }; extern "C" void fn_00849de4(A_* s) { *(vptr_t*)s = (void*)(g_00849de4_0); k_(s); s->b0 = 0; s->b2 = 0; __builtin_memset(s->a, 0, 64); stub_008498b0(s); }
