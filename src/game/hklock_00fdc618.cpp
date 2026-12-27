extern "C" void stub_any();
#include "wkc2.h"
struct C_00fdc618 { int z; s8 t; };
struct P_00fdc618 { C_00fdc618* a; C_00fdc618* b; };
struct V_00fdc618 { virtual void v0(); virtual void v1(); virtual void v2(); virtual void go(P_00fdc618*); };
struct T_00fdc618 { V_00fdc618* m[8][8]; V_00fdc618* get(int a, int b) { return m[a][b]; } };
extern "C" void fn_00fdc618(T_00fdc618* t, P_00fdc618* p, int n) { for (int i = 0; i < n; i++) { t->get(p->a->t, p->b->t)->go(p); p++; } }
// as .fn_00fdc618 00fdc618
