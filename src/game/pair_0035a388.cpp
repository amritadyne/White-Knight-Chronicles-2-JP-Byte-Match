#include "wkc2.h"
struct NW; struct W1 { char p0[72]; struct N72* k72; struct SN* k76; char p1[28]; struct T3* k108; char p2[8]; struct S2* k120; struct W4* k124; NW* k128; char p3[32]; struct KA4* k164; struct NW2* k168; }; extern W1* g_014a54b8;
struct GG { struct W0* k0; struct HH* k4; struct K8* k8; char p0[8]; struct MG* k20; char p1[8]; struct K32* k32; char p2[8]; struct K44* k44; u32 k48; struct K52* k52; char p3[20]; struct K76* k76; u32 k80; struct K84* k84; u32 k88; struct K92* k92; struct K96* k96; struct K100* k100; struct K104* k104; u32 k108; struct K112* k112; struct K116* k116; struct PM* k120; char p4[12]; struct K136* k136; struct K140* k140; struct K144* k144; struct K148* k148; char p6[8]; struct K160* k160; char p7[12]; struct K176* k176; char p5[8]; struct K188* k188; struct K192* k192; struct K196* k196; char p8[8]; struct K208* k208; u32 k212; struct K216* k216; char p9[28]; struct K248* k248; }; extern GG* g_014fae3c;
struct T1 { char p[36]; void* k36; u32 k40; char p0[24]; void* k68; void* k72; void* k76; char p1[48]; void* k128; char p2[128]; void* k260; void* k264; void* k268; void* k272; void* k276; char p3[4]; void* k284; char p4[8]; void* k296; char p5[20]; void* k320; }; struct T3 { char p[8]; T1* k8; }; struct TX { const char* p; }; extern u32 g_01352830;
struct X; struct AG { u32 a; X* b; };
extern "C" int fn_0003f9e4(AG*);
extern "C" float fn_0003fa18(AG*);
extern "C" const char* fn_0003faac(AG*);
extern "C" int fn_0003fab4(AG*, int);
extern u32 g_011aff30;
extern "C" u32 fn_000769b4(u32*, const char*, int, int, int, int);
static inline u32 hs(const char* s) { return fn_000769b4(&g_011aff30, s, 0, -1, 0, 0); }
static inline u32 id2(AG* a) { if (a->a != 2) return fn_0003f9e4(a); return hs(fn_0003faac(a)); }
static inline u32 id3(AG*& a) { if (a->a == 2) return hs(fn_0003faac(a++)); if (a->a == 0) return fn_0003f9e4(a++); return 0; }
struct O { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void v4(); virtual void v5(); virtual void v6(); virtual u32 v7(int);  };
extern "C" O* fn_003a16b0(void*, u32);
extern "C" void fn_003c1c5c(void*, u32, u32, bool);
extern "C" void fn_002e8d08(W0*);
extern "C" int fn_0035a388(AG* a, int n) { void* m = g_014a54b8->k108->k8->k268; u32 h = id2(a); a++; u32 z = id2(a); bool f = false; if (n > 2) f = fn_0003f9e4(a + 1) != 0; O* o = fn_003a16b0(m, h); if (!o) return 0; fn_003c1c5c(m, o->v7(0), z, f); fn_002e8d08(g_014fae3c->k0); return 1; }
