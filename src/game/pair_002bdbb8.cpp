#include "wkc2.h"
extern "C" struct N { char p[312]; N* n; }; struct L { char p[11684]; N *h, *f; }; extern "C" void fn_002bdbb8(L* l, N* p, N* n) { if (p) p->n = n->n; else l->h = n->n; n->n = l->f; l->f = n; }
