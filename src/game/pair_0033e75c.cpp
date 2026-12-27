#include "wkc2.h"
struct R { char p[16680]; float v; }; struct Q { char p[508]; R* r; }; struct G { Q* q; }; extern G* g_0033e75c_0; extern "C" void fn_0003facc(void*, float);
extern "C" int fn_0033e75c(void* s) { Q* q = g_0033e75c_0->q; float v = 1.0f; if (q && q->r) { v = q->r->v; } fn_0003facc(s, v); return 1; }
