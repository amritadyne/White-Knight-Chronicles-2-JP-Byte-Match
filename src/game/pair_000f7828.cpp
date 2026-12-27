#include "wkc2.h"
struct P { int z; void (*fn)(void*); void* a; char q[2000]; volatile u32 f; }; struct S { char p0[16]; P* p; };
extern "C" void fn_000f7828(S* s) { P* p = s->p; if (p) { p->f |= 1; p->f |= 8; if (p->fn) p->fn(p->a); } }
