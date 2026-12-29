#include "wkc2.h"
struct NW; struct W1 { char p0[72]; struct N72* k72; struct SN* k76; char p1[28]; struct T3* k108; char p2[8]; struct S2* k120; struct W4* k124; NW* k128; char p3[32]; struct KA4* k164; struct NW2* k168; }; extern W1* g_014a54b8;
struct GG { struct W0* k0; struct HH* k4; struct K8* k8; char p0[8]; struct MG* k20; char p1[8]; struct K32* k32; char p2[8]; struct K44* k44; u32 k48; struct K52* k52; char p3[20]; struct K76* k76; u32 k80; struct K84* k84; u32 k88; struct K92* k92; struct K96* k96; struct K100* k100; struct K104* k104; u32 k108; struct K112* k112; struct K116* k116; struct PM* k120; char p4[12]; struct K136* k136; struct K140* k140; struct K144* k144; struct K148* k148; char p6[8]; struct K160* k160; char p7[12]; struct K176* k176; char p5[8]; struct K188* k188; struct K192* k192; struct K196* k196; char p8[8]; struct K208* k208; u32 k212; struct K216* k216; char p9[28]; struct K248* k248; }; extern GG* g_014fae3c;
struct T1 { char p[36]; void* k36; u32 k40; char p0[24]; void* k68; void* k72; void* k76; char p1[48]; void* k128; char p2[128]; void* k260; void* k264; void* k268; void* k272; void* k276; char p3[4]; void* k284; char p4[8]; void* k296; char p5[20]; void* k320; }; struct T3 { char p[8]; T1* k8; }; struct TX { const char* p; }; extern u32 g_01352830;
struct L { char p[2012]; u32 hi:30, f1:1, f0:1; char q[18912]; int k20928; }; struct N9 { char p[21216]; L l; }; struct NW { char p[856012]; N9* n; char q[744]; u64 w; char r[4384]; u32 k861152; L* gl() { return n ? &n->l : 0; } };
struct K; struct PM { char p[6048]; u64 t:1, z:63; }; struct K192 { char p[4424]; u64 a:24; bool b:1; }; struct XO { char p[57]; u8 b57; }; struct BB { char p[4332]; u32 k4332; }; struct K104 { u32 k0; BB* k4; }; struct RR;
extern "C" K* fn_0040b90c(void*);
extern "C" int fn_0040ba10(void*, u32*, u32*);
extern "C" int fn_0040de98(K*, u32, u32);
extern "C" int fn_002e2744(W0*, int);
extern "C" int fn_002eefb0(W0*);
extern "C" int fn_00bc5340(PM*);
extern "C" int fn_00bc5e90(K144*);
extern "C" int fn_00bc6770(K192*, int);
extern "C" int fn_00652bd8(K32*, int);
extern "C" u32 fn_002e9830(W0*);
extern "C" XO* fn_002919b8(K160*, u32);
extern "C" int fn_00294cf8(XO*);
extern "C" int fn_000fcd2c(NW*);
extern "C" int fn_008032a4(BB*);
extern "C" RR* fn_000be218(N72*, int);
extern "C" int fn_000be528(N72*, int, RR*, int, int, int, int);
static inline void de(K* q, const u32& a, const u32& b) { fn_0040de98(q, a, b); } static inline void de2(K* q, const u32* a, const u32* b) { fn_0040de98(q, *a, *b); }
extern "C" int fn_0034c9f0() { void* m = g_014a54b8->k108->k8->k260; K* q = fn_0040b90c(m); u32 a, b; W0* w = g_014fae3c->k0; fn_0040ba10(m, &a, &b); fn_0040de98(q, a, b); fn_002e2744(w, 2); fn_002eefb0(w); if (g_014fae3c->k120) { PM* p = g_014fae3c->k120; p->t = 0; fn_00bc5340(p); } if (g_014fae3c->k144) fn_00bc5e90(g_014fae3c->k144); K32* x = g_014fae3c->k32; if (x) { K192* y = g_014fae3c->k192; if (y && y->b) fn_00bc6770(y, 1); fn_00652bd8(x, 2); } XO* o = fn_002919b8(g_014fae3c->k160, fn_002e9830(w)); if (o) { fn_00294cf8(o); o->b57 &= ~1; } if (g_014fae3c->k104 && g_014fae3c->k104->k4) { BB* z = g_014fae3c->k104->k4; if (z->k4332) { NW* n = g_014a54b8->k128; if (n && n->k861152) fn_000fcd2c(n); fn_008032a4(z); } } N72* k = g_014a54b8->k72; fn_000be528(k, 0, fn_000be218(k, 2), 10303, 0, 0, 5); return 1; }
