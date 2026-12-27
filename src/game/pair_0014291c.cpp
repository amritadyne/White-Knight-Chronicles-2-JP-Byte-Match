#include "wkc2.h"
#include "wkc2.h"
struct E { int a, b, c, d; void* p; int f; }; struct F { int a[7]; void* p; int f; }; struct M { int z[3]; void (*fr)(void*); F f[32]; E e[32]; }; extern "C" int fn_00bc2f30(void*, int, u32);
extern "C" void fn_0014291c(M* m) { for (u64 i = 0; 32 > i; i++) { F* f = &m->f[i]; if (f->a[0]) m->fr(f->p); } for (u64 i = 0; i < 32; i++) { E* e = &m->e[i]; if (e->a && e->p) m->fr(e->p); } fn_00bc2f30(m->f, 0, 1152); fn_00bc2f30(m->e, 0, 768); }
