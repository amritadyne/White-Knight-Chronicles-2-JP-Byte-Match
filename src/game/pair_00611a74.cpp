#include "wkc2.h"
struct EE { char p[76]; u32 k76; u32 k80; struct X4* k84; char p1[184]; struct R2* k272; }; struct E8 { char p[8]; EE* k8; }; struct W1 { char p0[108]; E8* k108; struct S2* k112; }; extern W1* g_014a54b8;
struct H1 { char p[17]; u8 hi:4, lo:4; }; struct H { H1* p; };
struct C;
extern "C" C* fn_003fcb74(R2*, u32);
extern "C" H fn_0042d378(X4*, u32, int);
extern "C" s16 fn_003bbbec(C*, int, int, int);
extern "C" int fn_003bbabc(C*, u32, int);
struct S { char p[264]; u32 k264; s16 h268; };
extern "C" void fn_00611a74(S* s, int id) { EE* e = g_014a54b8->k108->k8; C* c = fn_003fcb74(e->k272, s->k264); if (c) { X4* x = e->k84; s->h268 = 0; s16 n = fn_003bbbec(c, 1, 1, 0); for (s16 i = 0; i < n; i++) { int r = fn_003bbabc(c, i, 0); H h = fn_0042d378(x, r, 0); if (h.p && r == id) { s->h268 = i; return; } } } }
