#include "wkc2.h"
struct K { int z, id; }; struct N { K* k; N* next[4]; }; struct S { char p[4244]; N* h[4]; };
extern "C" N* fn_00164ae4(S* s, int i, int id) { N* n; for (n = s->h[i]; n; n = n->next[i]) if (n->k->id == id) break; return n; }
