#include "wkc2.h"
struct N { u64 z; void* p; }; struct E { int a; int b; u64 t[7]; }; struct S { char p[36696]; E e[768]; }; extern "C" void fn_0013b2f0(void*);
extern "C" {
extern "C" void fn_00133390(S* s, int k) { if (!k) return; for (int i = 0; i < 768; i++) if (s->e[i].a == k) { E* e = &s->e[i]; fn_0013b2f0(e->t); __builtin_memset(e, 0, 64); return; } }
}
