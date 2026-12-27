#include "wkc2.h"
#include "wkc2.h"
struct E { char z[56]; }; struct H { char z[82]; u16 o; }; struct Q { H* h; }; struct G { char z[20]; int i; char z1[20]; Q* q; char z2[28]; u32 b : 1; u32 z3 : 31; }; extern G* g_014dcad8; extern "C" { void fn_00275a54(E*); const char* fn_00041bd0(void*); void fn_00275aa4(E*, const char*); }
extern "C" int fn_00230804(void* x, int k) { if (1 != k) return 1; G* g = g_014dcad8; g->b = 1; H* h = g->q->h; E* e = (E*)((char*)h + h->o) + g->i; fn_00275a54(e); fn_00275aa4(e, fn_00041bd0(x)); return 0;}
