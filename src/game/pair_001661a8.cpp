#include "wkc2.h"
#include "wkc2.h"
struct H; struct M { char z[388]; H* h[2]; }; struct N { M* m; int z; N* nx; }; struct S { char p0[4248]; N* n; char p1[5704]; void* q; };
extern "C" { void fn_002abf84(H*); u8 fn_002a9a3c(H*); void fn_002a9e28(void*); }
extern "C" void fn_001661a8(S* s) { u8 f = 1; for (N* n = s->n; n; n = n->nx) for (s64 i = 0; i != 2; i++) { H* h = n->m->h[i]; if (!h) break; if (fn_002a9a3c(h)) { if (f) fn_002a9e28(s->q); f = 0; fn_002abf84(h); } } }
