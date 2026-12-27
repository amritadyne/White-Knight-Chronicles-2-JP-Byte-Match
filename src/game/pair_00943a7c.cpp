#include "wkc2.h"
#include "wkc2.h"
struct X5 { char p0[10220]; u8 k; };
struct C6 { char z[232]; X5* x; }; extern C6* g_014fae3c; struct W4 { float a; }; extern W4* g_0150c460; struct Y8 { char z[256]; void* l; }; struct G1 { int z[2]; Y8* y; }; struct H4 { char z[40]; void* q; }; struct Gg { char z[104]; H4* h; G1* g; }; extern Gg* g_014a54b8; extern "C" { u8 fn_00bcc1a0(void*); void fn_00bcc1b0(void*, float); }
extern "C" int fn_00943a7c() { if (g_014fae3c->x->k) return 0; W4* p = g_0150c460; Gg* g = g_014a54b8; void* q = g->h->q; if (!(__builtin_fabsf(p->a) > 0.4f)) return 0; float k = fn_00bcc1a0(g->g->y->l) ? -1.0f : 1.0f; fn_00bcc1b0(q, k * p->a * 0.0785398185f); return 0; }
