#include "wkc2.h"
struct N { int z[2]; u16 k; char p[302]; N* n; }; struct S { char p[11064]; char q[620]; N* l; }; extern "C" u16 fn_002cc714(void*); 
extern "C" N* fn_002c037c(S* s) { for (N* n = s->l; n; n = n->n) if (n->k == fn_002cc714(&s->q)) return n; return 0; }
