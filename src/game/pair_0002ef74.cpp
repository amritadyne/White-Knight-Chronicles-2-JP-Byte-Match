#include "wkc2.h"
struct N { u32 f; int z; N* n; }; struct S { char p[64]; N* h; int z; N* c; };
extern "C" void fn_0002ef74(S* s) { for (N* n = s->h; n; n = n->n) if (n->f & 1) { s->c = n; return; } }
