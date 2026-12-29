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
struct K148 { char p[4376]; u64 w; bool fl() const { if ((w >> 31) & 1) return true; return false; } }; struct K140 { char p[11049]; u8 b11049; }; struct K192 { char p[4420]; u32 k4420; u64 w; bool f39() const { if ((w >> 39) & 1) return true; return false; } bool f38() const { if ((w >> 38) & 1) return true; return false; } };
extern "C" void fn_00bc6770(K192*, int);
extern "C" void fn_00bc6a00(K96*, int);
extern "C" int fn_00bc6980(K196*, u16, int);
extern "C" int fn_0034743c(AG* a) { int k = fn_0003f9e4(a); int z = 0; if (k == 1) { K192* q = g_014fae3c->k192; K196* h = g_014fae3c->k196; if (q) { u32 v = q->k4420; if (q->f39()) { if (!q->f38()) { z = 1; } else { if (g_014fae3c->k140) g_014fae3c->k140->b11049 = 1; fn_00bc6770(q, 1); fn_00bc6a00(g_014fae3c->k96, 0); fn_00bc6980(h, v, 1); } } } } else if (k == 2) { K148* r = g_014fae3c->k148; if (r && !r->fl()) { z = 1; } } fn_0003fab4(a + 1, z); return 1;  fn_0003fab4(a + 1, 0); return 1; }
