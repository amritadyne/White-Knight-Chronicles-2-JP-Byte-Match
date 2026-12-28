#include "wkc2.h"
struct L1 { u32 z; u16* id; u32 y[2]; int n; }; struct D { u32 z[2]; u32* v; char p[20]; int* idx; u32 y[2]; L1* l; }; struct S { u32 z[2]; void* a; u8 on; char p[79]; D* d; u32 y[2]; void* b; void* c; }; extern "C" { void* fn_00096b70(); void fn_00bc3a20(void*); void fn_00bc3a40(void*); } extern "C" static void __attribute__((noinline)) stub_000accb0(u32 p0, int p1, short p2) { __asm__ volatile ("" : : "r"(p0), "r"(p1), "r"(p2)); }

extern "C" {
extern "C" void fn_000aceb4(S* s) { if (!s->d || !s->a || !s->b || !s->c) return; s->on = 0; fn_00bc3a20(fn_00096b70()); for (int i = 0; i < s->d->l->n; i++) { int k = s->d->idx[i]; short id = s->d->l->id[i]; stub_000accb0(k < 0 ? 0 : s->d->v[k], i, id); } fn_00bc3a40(fn_00096b70()); }
}
