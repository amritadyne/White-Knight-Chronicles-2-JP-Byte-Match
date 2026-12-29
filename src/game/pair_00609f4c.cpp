#include "wkc2.h"
struct Y; struct N; struct N { char p[404]; Y* k404; };
struct S5;
extern "C" void fn_00053060(N*, Y*, u32);
extern "C" void fn_005ed18c(S5*, int);
struct S { char p[36]; S5* k36; char p1[1440]; u32 k1480, k1484, k1488, k1492, k1496, k1500, k1504, k1508; char p2[893]; u8 b2405, b2406; };
extern "C" void fn_00609f4c(S* s, const N* n0) { N* n = (N*)n0; if (!n0) return; Y* y = n->k404; if (!s->b2405) return; if (s->b2406) { fn_005ed18c(s->k36, 0); s->b2406 = 0; } for (int i = 0; i < 8; i++) if (s->k1488) fn_00053060(n, y, s->k1488 + i); for (int i = 0; i < 9; i++) if (s->k1484) fn_00053060(n, y, s->k1484 + i); for (int i = 0; i < 9; i++) if (s->k1504) fn_00053060(n, y, s->k1504 + i); for (int i = 0; i < 9; i++) if (s->k1508) fn_00053060(n, y, s->k1508 + i); if (s->k1500) fn_00053060(n, y, s->k1500); if (s->k1480) fn_00053060(n, y, s->k1480); s->b2405 = 0; }
