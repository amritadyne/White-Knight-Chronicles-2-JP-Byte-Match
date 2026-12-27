#include "wkc2.h"
struct E { char p[404]; void* r; }; extern "C" u8 fn_008fb998(u32); extern "C" void fn_00bc8160(void*, void*, int, float); struct S { char q[36]; u32 p; char r[1534]; bool f; void dr(E* e, void* r) { if (f) { if (fn_008fb998(p)) { fn_00bc8160(e, r, 285, 1.0f); f = 0; } } } }; 
extern "C" void fn_0091f1d4(S* s, E* e) { s->dr(e, e->r); }
