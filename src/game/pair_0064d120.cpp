#include "wkc2.h"
struct S { char p0[36]; void* p; char q[320]; u16 b, a; char r[28]; int k; }; extern "C" void fn_005f49e8(void*, int, int, int);
extern "C" void fn_0064d120(S* s) { if (s->k == 1) { fn_005f49e8(s->p, 25, 0, 0); return; } if (s->a > 1 && s->b > 1) { fn_005f49e8(s->p, 163, 0, 0); return; } fn_005f49e8(s->p, 164, 0, 0); }
