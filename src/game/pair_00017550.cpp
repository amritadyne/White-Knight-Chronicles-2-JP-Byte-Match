#include "wkc2.h"
struct G { char p[12]; u16 h[62]; }; struct S { G g[7]; int k[7]; };
extern "C" int fn_00017550(S* s) { for (int i = 0; i < 7; i++) { if (s->k[i] != -1) for (int j = 0; j < 62; j++) if (s->g[i].h[j]) return 1; } return 0; }
