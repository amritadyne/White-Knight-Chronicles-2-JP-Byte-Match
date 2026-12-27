#include "wkc2.h"
#include "wkc2.h"
struct S { char p0[708]; int st, k; char p1[1728]; int e; };
extern u32 g_0152df50;
extern "C" void fn_008d5d84(S* s, int e) { switch (e) { case 0: s->e = 1; break; case (int)0x8002b406: s->e = 3; break; case (int)0x8002b401: break; case (int)0x8002b402: s->e = 5; break; case (int)0x8002b407: if (s->st == 0) { s->e = 2; break; } if (s->st != 1) break; default: s->e = 6; break; } s->k = 0; s->st = 3; g_0152df50 = 0; }
