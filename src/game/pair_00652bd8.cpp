#include "wkc2.h"
struct S; struct V { char p[4060]; int k4060; }; struct W0; struct K96; struct K76; struct NW { char p[861152]; int k861152; }; struct GG { W0* k0; char p[92]; K96* k96; }; extern GG* g_014fae3c; struct W1 { char p[76]; K76* k76; char q[48]; NW* k128; }; extern W1* g_014a54b8;
extern "C" void fn_0054ecec(int);
extern "C" void fn_00302ba0(W0*, int);
extern "C" void fn_000c09dc(S*, int, int, int, int, int);
extern "C" void fn_005fa854(V*);
extern "C" void fn_00bc6a00(K96*, int);
extern "C" void fn_000fcd2c(NW*);
extern "C" void fn_00014354(K76*, int, int);
extern "C" void fn_0001441c(K76*, int, int);
struct S { char p[272]; int k272, k276, k280; V* k284; u32 k288; union { u32 w; struct { u32 b31:1, z:3, b27:1, y:27; }; }; bool f23() const { if ((w >> 23) & 1) return true; return false; } };
extern "C" int fn_00652bd8(S* s, int m) { if (s->f23()) return 0; if (s->k280 == 1 && s->k284->k4060 != 3) return 0; K96* k = g_014fae3c->k96; if (!k || !s->k284) return -1; if (s->k276 != 3 && s->k272 == 2) { } else return 0; fn_0054ecec(0); fn_00302ba0(g_014fae3c->k0, 3); fn_000c09dc(s, 2, 20003, 0, 0, 5); s->k276 = 2; fn_005fa854(s->k284); fn_00bc6a00(k, 1); if (m == 1) s->b31 = 0; else if (m == 3) goto x; else s->b31 = 1; s->b27 = 1; x: if (g_014a54b8->k128->k861152) fn_000fcd2c(g_014a54b8->k128); if (m == 2) { s->b31 = 1; K76* q = g_014a54b8->k76; fn_00014354(q, 1, 1); fn_0001441c(q, 1, 1); } return 0; }
