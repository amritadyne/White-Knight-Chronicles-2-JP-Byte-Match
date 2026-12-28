#include "wkc2.h"
#include "wkc2.h"
struct E { char z[24]; u16 f; u16 z1; }; struct S { char z[2016]; E e[128]; E* a[128]; E* b[128]; u16 n; }; extern "C" void fn_00bc2f30(void*, int, u32);
extern "C" { static void __attribute__((noinline)) stub_000f4db8(S* p0) { __asm__ volatile ("" : : "r"(p0)); } }
extern "C" { static void __attribute__((noinline)) stub_000f4c44(S* p0) { __asm__ volatile ("" : : "r"(p0)); } }
extern "C" void fn_000f4f2c(S* s) { fn_00bc2f30(s->a, 0, 512); fn_00bc2f30(s->b, 0, 512); s->n = 0; for (int i = 0; i < 128; i++) { E* e = i + s->e; if (e->f & 1) { s->a[s->n] = e; s->b[s->n] = e; s->n++;} } stub_000f4db8(s); stub_000f4c44(s); }
