#include "wkc2.h"
struct U { char z[404]; void* q; }; struct C { s16 x, y; int idx() const { return x + y * 6; } }; struct S { char z[424]; C c; }; extern "C" { u32 fn_00048e64(U*, int, int); void fn_0004dfc8(U*, void*, u32, int, bool);
extern "C" void fn_007af114(S* s, U* u) { C* c = &s->c; void* q = u->q; for (int i = 0; i < 24; i++) { bool b = i == c->idx(); fn_0004dfc8(u, q, fn_00048e64(u, 2416, 880) + i, 1, b); } } }
