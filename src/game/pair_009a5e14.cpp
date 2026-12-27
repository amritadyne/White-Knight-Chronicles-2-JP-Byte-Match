#include "wkc2.h"
struct S { char p[19456]; void* a[256]; int n; };
extern "C" int fn_009a5e14(S* s, void* p) { if (!p) return 0; s->a[s->n++] = p; return 1; }
