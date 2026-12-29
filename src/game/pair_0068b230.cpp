#include "wkc2.h"
struct EE { char p[40]; struct K40* k40; char p5[32]; u32 k76; u32 k80; struct X4* k84; char p1[176]; struct K264* k264; u32 k268; struct R2* k272; }; struct E8 { char p[8]; EE* k8; char p1[4]; u8 b16; }; struct W1 { char p[64]; void* k64; char p0[40]; E8* k108; u32 k112, k116; struct S2* k120; }; extern W1* g_014a54b8;
struct M { char p[728]; }; struct K156 { char p[288]; M a[40]; }; struct W0; struct GG { W0* k0; char p[40]; struct K44* k44; char p0[48]; struct K96* k96; struct K100* k100; char p1[12]; struct K116* k116; char p2[20]; struct K140* k140; char p3[12]; K156* k156; struct K160* k160; char p4[28]; struct K192* k192; }; extern GG* g_014fae3c;
struct S; struct C;
extern "C" C* fn_002e9830(W0*);
extern "C" void* fn_002919b8(K160*, C*);
extern "C" struct D* fn_003fcb74(R2*, C*);
extern "C" struct IT* fn_00396070(struct D*, s16, s16, int);
extern "C" void* fn_0042d000(X4*, u32, int);
extern "C" u32 fn_003964b4(struct D*, u8, u16, int);
extern "C" u8 fn_003aca0c(struct D*);
struct IT { u32 k0; u8 p[3]; u8 b[2]; }; struct IU { u8 p[3]; u8 b3; u8 q[2]; u8 b6; }; struct S5 { char p[254]; u16 h254; }; struct S { char p[4288]; S5* k4288; };
extern "C" void* fn_0068b230(S* s, s16 a, s16 b) { C* c = fn_002e9830(g_014fae3c->k0); if (!c) return 0; if (!fn_002919b8(g_014fae3c->k160, c)) return 0; if (!g_014a54b8->k108) return 0; EE* e = g_014a54b8->k108->k8; if (!e) return 0; if (!e->k272) return 0; D* d = fn_003fcb74(e->k272, c); if (!d) return 0; X4* x = e->k84; if (!x) return 0; IT* i = fn_00396070(d, a, b, 3); if (!i) return 0; if (((IU*)i)->b6) return fn_0042d000(x, fn_003964b4(d, ((IU*)i)->b3, s->k4288->h254, 3), 0); u32 k = i->k0; if (k == 0x2763f57e && fn_003aca0c(d)) k = 0x58404594; return fn_0042d000(x, k, 0); }
