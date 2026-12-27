#include "wkc2.h"
struct S { char p[80]; int a[4]; };
extern "C" int fn_0002f08c(S* s, int x) { if (x) for (int i = 0; i < 4; i++) if (s->a[i] == x) { s->a[i] = 0; return 1; } return 0; }
