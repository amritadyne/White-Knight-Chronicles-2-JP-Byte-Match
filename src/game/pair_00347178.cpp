#include "wkc2.h"
struct NW; struct W1 { char p0[72]; struct N72* k72; struct SN* k76; char p1[28]; struct T3* k108; char p2[8]; struct S2* k120; struct W4* k124; NW* k128; char p3[32]; struct KA4* k164; struct NW2* k168; }; extern W1* g_014a54b8;
struct GG { struct W0* k0; struct HH* k4; struct K8* k8; char p0[8]; struct MG* k20; char p1[8]; struct K32* k32; char p2[8]; struct K44* k44; u32 k48; struct K52* k52; char p3[20]; struct K76* k76; u32 k80; struct K84* k84; u32 k88; struct K92* k92; struct K96* k96; struct K100* k100; struct K104* k104; u32 k108; struct K112* k112; struct K116* k116; struct PM* k120; char p4[12]; struct K136* k136; struct K140* k140; struct K144* k144; struct K148* k148; char p6[8]; struct K160* k160; char p7[12]; struct K176* k176; char p5[8]; struct K188* k188; struct K192* k192; struct K196* k196; char p8[8]; struct K208* k208; u32 k212; struct K216* k216; char p9[28]; struct K248* k248; }; extern GG* g_014fae3c;
struct X; struct AG { u32 a; X* b; };
extern "C" int fn_0003f9e4(AG*);
extern "C" float fn_0003fa18(AG*);
extern "C" const char* fn_0003faac(AG*);
extern "C" int fn_0003fab4(AG*, int);
extern u32 g_011aff30;
extern "C" u32 fn_000769b4(u32*, const char*, int, int, int, int);
static inline u32 hs(const char* s) { return fn_000769b4(&g_011aff30, s, 0, -1, 0, 0); }
static inline u32 id2(AG* a) { if (a->a != 2) return fn_0003f9e4(a); return hs(fn_0003faac(a)); }
static inline u32 id3(AG* a) { if (a->a == 2) return hs(fn_0003faac(a)); if (a->a == 0) return fn_0003f9e4(a); return 0; }
struct K144 { char p[4400]; union { u64 w; struct { u64 a:38, b:1, c:25; }; }; bool fl() const { if ((w >> 25) & 1) return true; return false; } }; struct PM { char p[4324]; int k4324; char q[1720]; bool t:1; u64 x:6; bool b:1; u64 y:8; s8 v; };
extern "C" void fn_00bc6710(K144*);
extern "C" int fn_00347178(AG* a) { K144* q = g_014fae3c->k144; if (q && q->fl()) { q->b = 0; fn_00bc6710(q); fn_0003fab4(a, 0); return 0; } PM* p = g_014fae3c->k120; if (p) { if (p->k4324 == 4) { int r = 0; if (p->b) r = (s8)(p->v + 1); fn_0003fab4(a, r); return 1; } if (p->t) { fn_0003fab4(a, 1); return 1; } } fn_0003fab4(a, 0); return 1; }
