#include "wkc2.h"
struct E { int z; int k; char p[26]; u8 on; char q[77]; }; struct S { char p[5344]; E e[3]; };
extern "C" E* fn_0001983c(S* s, int k) { for (int i = 0; i < 3; i++) if (s->e[i].on && s->e[i].k == k) return &s->e[i]; return 0; }
