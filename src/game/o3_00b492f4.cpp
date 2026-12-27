extern "C" void stub_any();
#include "wkc2.h"
struct Out_00b492f4 { u32 t; u32 a, b, c; u8 d, e; int g; };
static inline u32 h(u32 x) { switch (x) { case 0: return 6; case 1: return 1; case 2: return 2; case 3: return 3; case 4: return 4; case 5: return 5; case 6: return 6; case 7: return 7; } return 6; }
extern "C" int fn_00b76bc4(void*); extern "C" int fn_00b76bbc(void*); extern "C" int fn_00b76bec(void*);
struct T_00b492f4 { int x[2]; void* h; };
struct I_00b492f4 { u32 k; int a; };
void f_00b492f4(I_00b492f4* i, T_00b492f4* t, Out_00b492f4* o) { o->t = h(i->k); o->b = i->a; o->a = 0; o->c = 1; o->g = fn_00b76bc4(t->h); o->d = fn_00b76bbc(t->h); o->e = fn_00b76bec(t->h); }
// as ._Z10f_00b492f4P10I_00b492f4P10T_00b492f4P12Out_00b492f4 00b492f4
