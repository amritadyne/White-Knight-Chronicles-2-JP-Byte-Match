#include "wkc2.h"
struct A { char z[116]; const char* n; }; struct B { char z[8]; A** a; int n; }; struct L { B** a; int n; }; struct Q { char z[12]; L l; }; struct S { char z[132]; Q* q; }; extern "C" int fn_00bc3fa0(const char*, const char*);
extern "C" int fn_0009ed48(S* s, const char* k) { Q* q = s->q; if (!q) return -1; L* l = &q->l; int r = 0; for (int i = 0; i < l->n; i++) { B* b = l->a[i]; for (int j = 0; j < b->n; j++) { A* a = b->a[j]; if (a->n && fn_00bc3fa0(a->n, k) == 0) return r; r++; } } return -1; }
