#include "wkc2.h"
struct E { E() {} int a, b, k, v[3]; }; struct S { char z[4]; E* e; u16 z1, n; int f; }; 
struct Ptr;
typedef void* Q;
struct Ptr { E* p;  };
extern "C" Q fn_0045c1b4(S* s, int k) {
Ptr r; r.p = 0; if (s->f < 0) for (u16 i = 0; s->n > i; i++) if (s->e[i].k == k) { r.p = &s->e[i]; return *(Q*)&r; } return *(Q*)&r;
}
