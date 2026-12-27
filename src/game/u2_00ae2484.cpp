extern "C" void stub_any();
#include "wkc2.h"
#include "wkc2.h"
struct Al_00ae2484 { virtual void v0(); virtual void v1(void*, u32, void*, int); virtual void v2(); virtual void v3(); virtual void v4(); virtual void v5(); virtual void v6(); virtual void v7(); virtual void v8(); virtual void v9(); virtual void v10(); virtual void v11(); virtual void v12(); virtual void v13(); virtual void v14(); virtual void v15(); virtual void v16(); virtual void v17(); virtual void v18(); virtual void v19(); };
struct N_00ae2484 { N_00ae2484* nx; }; struct T_00ae2484 { Al_00ae2484* al; u32 w4; u32 w8; N_00ae2484* h; u32 a, b; };
void f_00ae2484(T_00ae2484* t) { while (t->h) { N_00ae2484* n = t->h; t->h = n->nx; t->al->v1(n, t->w4, 0, 0); } t->a = 0; t->b = 0; }
// as ._Z10f_00ae2484P10T_00ae2484 00ae2484
