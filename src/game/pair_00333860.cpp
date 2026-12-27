#include "wkc2.h"
struct N { int z; u32 a, b; int c; N* n; }; struct S { char p[16676]; N* h; };
extern "C" u32 fn_00333860(S* s, u32 i) { N* n = s->h; while (n) { if (i == 0) return n->a; i--; n = n->n; } return 0; }
