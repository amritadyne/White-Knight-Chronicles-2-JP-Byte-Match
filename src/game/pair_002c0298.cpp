#include "wkc2.h"
#include "wkc2.h"
struct T { u16 n; u16 a[4]; }; struct S { char z[11064]; char l[4]; }; extern "C" { void* fn_002cc708(void*); T* fn_002dbd04(void*, u16); }
extern "C" { static void __attribute__((noinline)) stub_002c0120(S* p0, u16 p1, u16 p2) { __asm__ volatile ("" : : "r"(p0), "r"(p1), "r"(p2)); } }
extern "C" void fn_002c0298(S* s, u16 k, u16 v) { if (k == 0xffff) return; for (u32 i = 0; i < fn_002dbd04(fn_002cc708(s->l), k)->n; i++) stub_002c0120(s, fn_002dbd04(fn_002cc708(s->l), k)->a[i], v); }
