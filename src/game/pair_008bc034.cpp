#include "wkc2.h"
struct E { int k; char p[76]; }; static E ta[4]; struct S { char p[192]; int k; };
extern "C" E* fn_008bc034(S* s) { for (E* e = ta; e->k; e++) if (e->k == s->k) return e; return 0; }
