#include "wkc2.h"
struct P2 { int a, b; }; struct S { P2 e[19]; int z; u32 m; };
extern "C" int fn_00952304(S* s, u32 i, P2* o) { if (s->m & (1 << i)) { *o = s->e[i]; return 1; } return 0; }
