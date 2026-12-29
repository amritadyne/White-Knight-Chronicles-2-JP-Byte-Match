#include "wkc2.h"
struct Y; struct N { char p[404]; Y* k404; };
extern "C" void fn_00044d28(N*, Y*, int, int, u32, int, int, int, int);
struct S { char p[40]; s16 h40, h42; char p1[52]; s16 h96, h98; char p2[388]; u16 h488; };
extern "C" int fn_0063c7dc(S* s, u8 b, N* n) { if (s->h96 > 1) { s->h40 += b ? -1 : 1; if (s->h40 < 0) s->h40 = s->h96 - 1; else if (s->h40 >= s->h96) s->h40 = 0; if (n) { Y* y = n->k404; if ((s16)(s->h40 * 10 + s->h42) >= s->h488) s->h42 = (s16)(s->h488 - 1) % 10; s->h98 = 10; if (s->h40 * 10 + 10 > s->h488) s->h98 = s->h488 % 10; fn_00044d28(n, y, 347, 3, s->h40 + 1, -3, 0, 0, 0); return 1; } } return 0; }
