#include "wkc2.h"
#include "wkc2.h"
struct A { int k; }; struct B { int z; A* a; }; struct N { char z[20]; B* b; }; struct S { char z[56]; char l[4]; }; extern "C" { N* fn_002e23a8(void*); N* fn_002e23d0(void*, N*); }
extern "C" int fn_002af588(S* s, int k) { for (N* n = fn_002e23a8(s->l); n; n = fn_002e23d0(s->l, n)) if (n->b->a->k == k) return 1; return 0; }
