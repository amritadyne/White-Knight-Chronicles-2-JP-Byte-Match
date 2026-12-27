#include "wkc2.h"
extern "C" struct Q { char p[13008]; u16 a : 12, b : 1, c : 3; }; struct G { char p[64]; Q* q; }; extern G* g_00509cb0_0; extern "C" void fn_00509cb0() { Q* q = g_00509cb0_0->q; if (q->b) q->b = 0; else q->b = 1; }
