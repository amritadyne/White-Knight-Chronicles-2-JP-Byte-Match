#include "wkc2.h"
struct U { char z[404]; void* q; }; struct S { char z[64640]; int x; }; extern "C" { u32 fn_00048e64(U*, int, int); void fn_0004dfc8(U*, void*, u32, int, bool);
extern "C" void fn_0078e984(S* s, U* u) { void* q = u->q; for (int i = 0; i < 2; i++) { bool b = i == s->x; fn_0004dfc8(u, q, fn_00048e64(u, 2668, 830) + i, 1, b); } } }
