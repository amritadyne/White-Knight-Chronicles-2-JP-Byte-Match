#include "wkc2.h"
struct E { int k; u32 a, b, c, d; }; struct S { char p[20392]; char m[156]; E e[30]; }; extern "C" { int fn_0105af08(void*, int); void fn_0105af28(void*); }
extern "C" {
extern "C" int fn_0011fa68(S* s, int k) { if (!k) return 1; if (fn_0105af08(s->m, 0)) return 0; for (int i = 0; i < 30; i++) if (s->e[i].k == k) { E* e = &s->e[i]; e->k = 0; e->a = 0; e->b = 0; e->c = 0; e->d = 0; fn_0105af28(s->m); return 1; } fn_0105af28(s->m); return 1; }
}
