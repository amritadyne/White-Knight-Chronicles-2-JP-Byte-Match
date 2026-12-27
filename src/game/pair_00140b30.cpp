#include "wkc2.h"
extern "C" struct Q { char p[856760]; u64 a : 50, b : 1, c : 1, d : 12; }; struct G { char p[128]; Q* q; }; extern G* g_00140b30_0; extern "C" void fn_00140b30(void*, u8* o) { Q* q = g_00140b30_0->q; q->b = 0; q->c = 1; *o = 1; }
