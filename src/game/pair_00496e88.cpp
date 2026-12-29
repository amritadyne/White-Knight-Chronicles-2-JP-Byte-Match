#include "wkc2.h"
struct Sv { u32 t, v; };
struct T1 { const char* k0; }; struct K52; struct GT { char p[8]; bool b8; char q[43]; K52* k52; }; extern GT* g_014fad7c; struct K260; struct EE { char p[260]; K260* k260; }; struct E8 { char p[8]; EE* k8; }; struct W1 { char p[108]; E8* k108; }; extern W1* g_014a54b8; struct R2 { u32 k0; u32 k132; char s[128]; char p1[508]; u32 k772; char p2[784]; u32 k1560; char p3[256]; u32 k1820; char p4[256]; u32 k2080; char p5[256]; u32 k2340; };
extern "C" u32 fn_00041b4c(Sv*);
struct R { char p[128]; R2 r2; }; extern "C" R* fn_0040b90c(K260*);
extern "C" T1* fn_00033138(K52*, u32, int);
extern "C" void fn_00bc2f10(char*, const char*, int);

extern "C" int fn_00496e88(Sv* a) { GT* g = g_014fad7c; if (!g->b8) return 1; u32 x = fn_00041b4c(a++); u32 y = fn_00041b4c(a++); u32 z = fn_00041b4c(a++); u32 u = fn_00041b4c(a++); u32 v = fn_00041b4c(a++); u32 w = fn_00041b4c(a); R* rr = fn_0040b90c(g_014a54b8->k108->k8->k260); R2* r = &rr->r2; if (!rr) return 0; r->k132 = x; r->k772 = y; r->k1560 = z; r->k1820 = u; r->k2080 = v; r->k2340 = w; if (x) { T1* q = fn_00033138(g_014fad7c->k52, x, 1); if (q) { fn_00bc2f10(r->s, q->k0 ? q->k0 : "", 127); r->s[127] = 0; } r->k132 = 0; } return 1; }
