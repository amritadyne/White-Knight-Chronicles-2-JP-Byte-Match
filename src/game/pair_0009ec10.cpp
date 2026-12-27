#include "wkc2.h"
struct A { char z[116]; const char* n; }; struct B { char z[8]; A** a; int n; }; struct L { B** a; int n; }; struct Q { char z[12]; L l; }; struct S { char z[132]; Q* q; }; extern "C" int fn_00bc3fa0(const char*, const char*);
extern "C" A* fn_0009ec10(S* s, const char* k) { Q* q = s->q; if (!q) return 0; L* l = &q->l; for (int i = 0; i < l->n; i++) { B* b = l->a[i]; for (int j = 0; j < b->n; j++) { const char* n = b->a[j]->n; if (n && fn_00bc3fa0(n, k) == 0) return b->a[j]; } } return 0; }
