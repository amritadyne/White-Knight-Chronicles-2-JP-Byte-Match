#include "wkc2.h"
struct P2 { u32 a; u8 b; }; struct E { u16 a, b; float f; P2 p[8]; u8 n; }; struct B { E e[32]; u32 n; }; struct X { char p[139688]; B b; }; struct X0 { X* x; }; struct S { u32 z[2]; X0* a; void* m; }; extern "C" { signed char fn_00575440(void*, u16, float, u16, u8); void fn_00575338(void*, u32, u8, int); }
extern "C" {
extern "C" void fn_0057ace8(S* s) { B* b = &s->a->x->b; void* m = s->m; for (u32 i = 0; i < b->n; i++) { E* e = &b->e[i]; signed char h = fn_00575440(m, e->a, e->f, e->b, e->n); for (u32 j = 0; j < e->n; j++) fn_00575338(m, e->p[j].a, e->p[j].b, h); } b->n = 0; }
}
