#include "wkc2.h"
#include "wkc2.h"
struct E { char z[20]; u32 id; char z1[128]; }; struct T { E e[101]; u16 n; }; struct S { int z; T* t; }; extern "C" { extern char g_011aff30[]; u32 fn_000769b4(void*, const char*, int, int, int, int); void* fn_00bc2f30(void*, int, u32); void* fn_00bc2ef0(void*, const void*, u32); }
extern "C" { static void __attribute__((noinline)) stub_003f5368(S* p0, u32 p1) { __asm__ volatile ("" : : "r"(p0), "r"(p1)); } }
extern "C" void fn_003f916c(S* s, const char* k) { if (!k || !s->t) return; u32 id = fn_000769b4(g_011aff30, k, 0, -1, 0, 0); T* t = s->t;  E* b = t->e; for (u16 i = 0; i < t->n; i++) { E* e = &b[i]; if (e->id == id) { int n = t->n; int j = i + 1; if (n > j) fn_00bc2ef0(e, e + 1, (t->n - i - 1) * sizeof(E)); fn_00bc2f30(&b[s->t->n - 1], 0, sizeof(E)); s->t->n--; stub_003f5368(s, id); return; } } }
