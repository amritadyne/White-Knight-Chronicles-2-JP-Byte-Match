#include "wkc2.h"
#include "wkc2.h"
struct N { char z[16]; void (*cb)(N*); char z1[24]; N* pv; N* nx; }; struct S { N a; N e; };
extern "C" void fn_002e2154(S* s) { N* n = s->a.nx; while (n != &s->e) { N* q = n; if (q->cb) q->cb(q); n = q->nx; } s->a.pv = 0; s->a.nx = n; s->e.pv = (N*)s; s->e.nx = 0; }
