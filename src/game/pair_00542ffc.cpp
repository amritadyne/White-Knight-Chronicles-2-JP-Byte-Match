#include "wkc2.h"
extern "C" void* fn_00bc2ef0(void*, const void*, u32); struct K { int v; float t; }; struct S { K* p; int cap, n; }; extern "C" static int __attribute__((noinline)) stub_00541948(S* p0, float p1) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "f"(p1)); return r; }

extern "C" {
extern "C" void fn_00542ffc(S* s, const K* k) { if (s->n == s->cap) return; int i = stub_00541948(s, k->t); if (i < s->n) fn_00bc2ef0(&s->p[i + 1], &s->p[i], (char*)&s->p[s->n] - (char*)&s->p[i]); s->p[i] = *k; s->n++; }
}
