#include "wkc2.h"
struct T8 { char p[856760]; u64 z : 1; u64 z2 : 59; u64 b : 1; u64 y : 3; }; struct G { char p[128]; T8* t; }; struct O2 { char p[16684]; u8 on; }; struct O1 { char p[508]; O2* o; }; struct R { O1* a; }; extern "C" { extern G* g_0033e654_0; extern R* g_0033e654_1; int fn_0003f9e4(void*); void fn_00144a80(int); void fn_00144c8c(); void fn_00144b84(); void fn_00144bdc(); void fn_00144c34(); }
extern "C" {
extern "C" int fn_0033e654(void* s) { int k = fn_0003f9e4(s); T8* t = g_0033e654_0->t; switch (k) { case 0: fn_00144c8c(); break; case 1: fn_00144c34(); break; case 2: fn_00144bdc(); break; case 3: fn_00144b84(); break; case 4: fn_00144a80(1); break; case 5: fn_00144a80(0); t->b = 0; break; } if (k == 3) g_0033e654_1->a->o->on = 1; return 1; }
}
