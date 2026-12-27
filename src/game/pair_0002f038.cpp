#include "wkc2.h"
struct S { char p[80]; int a[4]; };
extern "C" int fn_0002f038(S* s, int x) { if (x) for (int i = 0; i < 4; i++) if (!s->a[i]) { s->a[i] = x; return 1; } return 0; }
