#include "wkc2.h"
struct EE { char p[76]; u32 k76; u32 k80; struct X4* k84; char p1[184]; struct R2* k272; }; struct E8 { char p[8]; EE* k8; }; struct W1 { char p0[108]; E8* k108; struct S2* k112; }; extern W1* g_014a54b8;
struct C; struct R { u8 b; };
extern "C" C* fn_003fcb74(R2*, u32);
extern "C" void* fn_0042d284(X4*, void*, int);
extern "C" R* fn_003963f0(C*, u8, int);
extern "C" R* fn_0039669c(C*, u16, int);
extern "C" void fn_00396184(C*, s16, s16, u32, bool, int);
struct S { char p[1200]; s16 h1200, h1202; char p1[600]; u32 k1804; };
extern "C" int fn_00610bac(S* s, int id, int a, int b) { EE* e = g_014a54b8->k108->k8; C* c = fn_003fcb74(e->k272, s->k1804); X4* x = e->k84; if (!c) return -1; if (a) { R* r; if (!b) { r = 0; if (!fn_0042d284(x, (void*)id, 0)) r = fn_003963f0(c, id, 0); } else { fn_003963f0(c, id, 0); r = fn_0039669c(c, id, 0); } u32 k; bool v; if (r) { k = r->b; v = true; } else { k = id; v = false; } fn_00396184(c, s->h1202, s->h1200, k, v, 0); } return s->h1200; }
