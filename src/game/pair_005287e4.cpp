#include "wkc2.h"
struct E { int a, k; }; struct S { E e[128]; int n; }; extern "C" { void* fn_00096b70(); void fn_00bc3a20(void*); void fn_00bc3a40(void*); void* fn_00bc2ee0(void*, const void*, u32); } extern "C" { static void __attribute__((noinline)) stub_00528764(E* a0) { __asm__ volatile ("" : : "r"(a0)); } }

extern "C" int fn_005287e4(S* s, int* p) { if (p) { E* b = s->e; E* e = b; for (int i = 0; i != s->n; i++, e++) if (e->k == *p) { fn_00bc3a20(fn_00096b70()); stub_00528764(e); fn_00bc3a40(fn_00096b70()); s->n--; int m = s->n - i; if (m > 0) fn_00bc2ee0(e, e + 1, m * 8); E* z = (E*)((u32)s->n * 8 + (u32)b); z->a = 0; z->k = 0; return 1; } } return 0; }
