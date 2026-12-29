#include "wkc2.h"
struct EE { char p[40]; struct K40* k40; char p5[32]; u32 k76; u32 k80; struct X4* k84; char p1[176]; struct K264* k264; u32 k268; struct R2* k272; }; struct E8 { char p[8]; EE* k8; char p1[4]; u8 b16; }; struct W1 { char p[64]; void* k64; char p0[40]; E8* k108; u32 k112, k116; struct S2* k120; }; extern W1* g_014a54b8;
struct M { char p[728]; }; struct K156 { char p[288]; M a[40]; }; struct W0; struct GG { W0* k0; char p[40]; struct K44* k44; char p0[48]; struct K96* k96; struct K100* k100; char p1[12]; struct K116* k116; char p2[20]; struct K140* k140; char p3[12]; K156* k156; struct K160* k160; char p4[28]; struct K192* k192; }; extern GG* g_014fae3c;
extern "C" void fn_002f00e4(W0*, int, int, int, int, int);
extern "C" int fn_00bc53c0(K116*);
extern "C" void fn_00bc53d0(K116*, int);
extern "C" void fn_000210fc(S2*, u32);
extern u32 g_0141f068; struct V { char p[4060]; int k4060; }; struct S { char p[272]; int k272, k276, k280; V* k284; u32 k288; u32 a:3; u32 f28:1, f27:1, b:27; };
extern "C" int fn_00653d0c(S* s) { fn_002f00e4(g_014fae3c->k0, 1007, 0, 0, 5, 0); if (!g_014fae3c->k96 || !s->k284) return -1; S2* q = g_014a54b8->k120; K116* k = g_014fae3c->k116; if (k && fn_00bc53c0(k)) fn_00bc53d0(k, 0); if (s->k276 != 3) return -1; if (s->k272 != 2) return -1; if (s->k284->k4060) return -1; s->k280 = 1; s->f27 = 0; s->f28 = 1; fn_000210fc(q, g_0141f068); return 0; }
