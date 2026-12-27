#include "wkc2.h"
struct G { void* a; char p[156]; void* b; }; struct Q { char p[5632]; u8 k; }; struct S { char p[24]; int x; };
extern G* g_014fae3c; extern "C" Q* fn_002919b8(void*, void*); extern "C" void* fn_002e9830(void*); extern "C" void fn_0003fab4(void*, int); 
extern "C" int fn_0033fb24(S* s) { void* r = fn_002e9830(g_014fae3c->a); Q* q = fn_002919b8(g_014fae3c->b, r); u8 k = q->k; int d; switch (k) { case 0: d = 1; break; case 3: d = -1; break; default: d = 0; } fn_0003fab4(&s->x, d); return 1; }
