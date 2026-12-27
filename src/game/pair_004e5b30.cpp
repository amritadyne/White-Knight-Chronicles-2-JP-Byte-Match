#include "wkc2.h"
extern "C" struct Q { char p[1480]; u64 a : 35, b : 1, c : 1, d : 27; }; struct G { char p[44]; Q* q; }; extern G* g_004e5b30_0; extern "C" int fn_004e5b30() { g_004e5b30_0->q->b = 1; g_004e5b30_0->q->c = 1; return 1; }
