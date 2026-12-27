#include "wkc2.h"
struct K { int k; u32 v; }; extern K tk[]; struct S { char p[428]; int k; };
extern "C" u32 fn_007de63c(S* s) { for (int i = 0; i < 7; i++) if (tk[i].k == s->k) return tk[i].v; return 0; }
