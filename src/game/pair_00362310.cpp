#include "wkc2.h"
struct E { u32 k0; u8 b4; }; struct I { char p[60]; E e[11]; }; struct R { char p[28]; u16 h28; I* k32; }; struct W { char p[3192]; u32 a:1, z:31; }; struct W2 { u32 k0; W* k4; }; struct T { char p[60]; void* k60; char q[196]; W2* k260; void* k264; }; struct S { u32 k0, k4; T* k8; };
extern "C" R* fn_004b3aa4(void*);
extern "C" u32 fn_004b3b24(void*);
extern "C" void fn_003d9784(void*, u32, u8);
extern "C" void fn_00362310(S* s) { T* t = s->k8; if (!t) return; W2* w = t->k260; if (!w) return; if (w->k4->a) return; w->k4->a = 1; void* m = t->k264; if (!m) return; void* k = t->k60; if (!k) return; R* r = fn_004b3aa4(k); if (!r) return; u32 n = fn_004b3b24(k); if (!n) return; for (u32 i = 0; i < n; i++, r++) { if (!r) continue; I* it = r->k32; if (!it) continue; int c = r->h28; for (int j = 0; j != c; j++, it++) { E* e = it->e; for (int x = 0; x < 11; x++, e++) { if (e && e->k0) fn_003d9784(m, e->k0, e->b4); } } } }
