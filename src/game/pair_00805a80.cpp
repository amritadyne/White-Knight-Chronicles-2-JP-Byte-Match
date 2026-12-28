#include "wkc2.h"
struct R { bool b; u32 v; }; struct E { char p[32]; u32 v; }; struct S { char p[46]; short i; char q[6320]; E* e; void* h; char r[24]; u8 k; }; extern "C" void fn_00802a18(void*, R, E*);
extern "C" {
extern "C" void fn_00805a80(S* s) { E* e = &s->e[(short)s->i]; R r; r.b = !(s->k == 0 & (u16)s->i == 0); r.v = e->v; fn_00802a18(s->h, r, e); }
}
