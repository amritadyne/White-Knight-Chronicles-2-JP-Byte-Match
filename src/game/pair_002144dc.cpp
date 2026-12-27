#include "wkc2.h"
#include "wkc2.h"
struct X5 { X5() {} void* a; void* b; char z[92]; void* c; }; extern X5* g_014fae3c; struct R5 { char z[34]; u16 k; }; struct E { u32 id; char z[380]; }; struct S { char p0[280]; s16 n; char p1[118]; E e[8]; };
extern "C" { static void __attribute__((noinline)) stub_002144b8(S* p0, u16 p1, int p2) { __asm__ volatile ("" : : "r"(p0), "r"(p1), "r"(p2)); } }
extern "C" { static void __attribute__((noinline)) stub_00213a8c(S* p0) { __asm__ volatile ("" : : "r"(p0)); } }
extern "C" R5* fn_0016820c(void*, u32);
extern "C" void fn_002144dc(S* s) { void* b = g_014fae3c->b; __typeof__(g_014fae3c->c) x_0 = g_014fae3c->c; if (g_014fae3c->a && b && x_0) { for (int i = 0; i < s->n; i++) { R5* r = fn_0016820c(b, s->e[i].id); if (r) if (r->k) stub_002144b8(s, i, 0); } stub_00213a8c(s); }}
