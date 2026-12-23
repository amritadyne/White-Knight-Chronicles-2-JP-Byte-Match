extern "C" void stub_any();
#include "wkc2.h"
struct C { int z; s8 t; };
struct P { C* a; C* b; };
struct V { virtual void v0(); virtual void v1(); virtual void v2(); virtual void go(P*); };
struct T { V* m[8][8]; V* get(int a, int b) { return m[a][b]; } };
extern "C" void fn_00fdc618(T* t, P* p, int n) { for (int i = 0; i < n; i++) { t->get(p->a->t, p->b->t)->go(p); p++; } }
// as .fn_00fdc618 00fdc618
