#include "wkc2.h"
struct NW; struct W1 { char p0[72]; struct N72* k72; struct SN* k76; char p1[28]; struct T3* k108; char p2[8]; struct S2* k120; struct W4* k124; NW* k128; char p3[32]; struct KA4* k164; struct NW2* k168; }; extern W1* g_014a54b8;
struct W0 { char p[508]; void* k508; }; struct GG { struct W0* k0; struct HH* k4; struct K8* k8; char p0[8]; struct MG* k20; char p1[8]; struct K32* k32; char p2[8]; struct K44* k44; u32 k48; struct K52* k52; char p3[20]; struct K76* k76; u32 k80; struct K84* k84; u32 k88; struct K92* k92; struct K96* k96; struct K100* k100; struct K104* k104; u32 k108; struct K112* k112; struct K116* k116; struct PM* k120; char p4[12]; struct K136* k136; struct K140* k140; struct K144* k144; struct K148* k148; char p6[8]; struct K160* k160; char p7[12]; struct K176* k176; char p5[8]; struct K188* k188; struct K192* k192; struct K196* k196; char p8[8]; struct K208* k208; u32 k212; struct K216* k216; char p9[28]; struct K248* k248; }; extern GG* g_014fae3c;
struct X; struct AG { u32 a; X* b; };
extern "C" int fn_0003f9e4(AG*);
extern "C" float fn_0003fa18(AG*);
extern "C" const char* fn_0003faac(AG*);
extern "C" int fn_0003fab4(AG*, int);
extern u32 g_011aff30;
extern "C" u32 fn_000769b4(u32*, const char*, int, int, int, int);
static inline u32 hs(const char* s) { return fn_000769b4(&g_011aff30, s, 0, -1, 0, 0); }
static inline u32 id2(AG*& a) { if (a->a != 2) return fn_0003f9e4(a++); return hs(fn_0003faac(a++)); }
static inline u32 id3(AG* a) { if (a->a == 2) return hs(fn_0003faac(a)); if (a->a == 0) return fn_0003f9e4(a); return 0; }
struct E { char p[28]; u32 k28; }; struct P2 { char p[8]; u32 k8; }; struct K112 { char p[320]; P2* k320; }; struct PP;
extern "C" E* fn_00310434(K100*, u32, u16);
extern "C" PP* fn_002e59c8(W0*, u32);
extern "C" u8 fn_002206dc(K112*, u32, PP*);
extern "C" void fn_00334ab0(void*, u32, int, int, int);
extern "C" int fn_0034e8e0(AG* a) { u32 h = id2(a); int k = fn_0003f9e4(a); W0* w = g_014fae3c->k0; K112* q = g_014fae3c->k112; E* e = fn_00310434(g_014fae3c->k100, h, k); if (e) { void* b = w->k508; if (k == 3 || k == 5) { PP* p = fn_002e59c8(w, h); if (p && fn_002206dc(q, h, p) && q->k320) fn_00334ab0(b, q->k320->k8, 0, 0, 0); } else if (k == 4 || k == 6 || k == 7 || k == 8 || k == 9) fn_00334ab0(b, e->k28, 0, 0, 0); } return 1; }
